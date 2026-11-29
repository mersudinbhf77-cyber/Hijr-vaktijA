# -*- coding: utf-8 -*-
"""
Upload na YouTube preko YouTube Data API v3 (opcionalno – možete i ručno kroz YouTube Studio).

PRIJE PRVOG POKRETANJA:
 1. Google Cloud Console -> novi projekat -> uključite "YouTube Data API v3".
 2. OAuth consent screen (External) + OAuth Client ID tipa "Desktop app" -> preuzmite client_secret.json
    u korijen ovog projekta (NE commitujte ga – već je u .gitignore).
 3. pip install google-api-python-client google-auth-oauthlib
 4. python -m src.youtube_upload 1 18 --privacy private

OGRANIČENJA:
 - Kvota: 10.000 jedinica/dan. Upload videa = 1600, thumbnail = 50, titl = 400, dodavanje u plejlistu = 50
   -> realno ~4 videa dnevno sa titlovima. Zato je i plan objave "jedna sura dnevno".
 - Videi uploadovani preko NEVERIFIKOVANOG API projekta ostaju PRIVATNI dok Google ne odobri
   "API audit" (formular: YouTube API Services – Audit and Quota Extension). Do tada ih nakon
   uploada ručno prebacite u Public/Scheduled u YouTube Studiju, ili uploadujte ručno.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.force-ssl"]
STATE = ROOT / "output" / "youtube" / "upload_state.json"


def service():
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    tok = ROOT / "token.json"
    creds = Credentials.from_authorized_user_file(str(tok), SCOPES) if tok.exists() else None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            creds = InstalledAppFlow.from_client_secrets_file(str(ROOT / "client_secret.json"), SCOPES).run_local_server(port=0)
        tok.write_text(creds.to_json())
    return build("youtube", "v3", credentials=creds)


def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {"videos": {}, "playlists": {}}


def save_state(st):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, indent=1))


def ensure_playlist(yt, st, pl):
    if pl["title"] in st["playlists"]:
        return st["playlists"][pl["title"]]
    body = dict(snippet=dict(title=pl["title"][:150], defaultLanguage="en",
                             description="Holy Qur'an – Arabic recitation with English and Bosnian translation."),
                status=dict(privacyStatus="public"),
                localizations={"bs": dict(title=pl["title_bs"][:150], description="Kur'an – učenje s prijevodom na bosanski.")})
    r = yt.playlists().insert(part="snippet,status,localizations", body=body).execute()
    st["playlists"][pl["title"]] = r["id"]
    save_state(st)
    return r["id"]


def upload(yt, n, privacy, publish_at=None):
    from googleapiclient.http import MediaFileUpload
    meta = json.loads((ROOT / "output" / "youtube" / "surahs" / f"{n:03d}.json").read_text(encoding="utf-8"))
    vdir = next((ROOT / "output" / "videos").glob(f"{n:03d}_*"))
    status = dict(privacyStatus=privacy, selfDeclaredMadeForKids=False, containsSyntheticMedia=False)
    if publish_at:
        status.update(privacyStatus="private", publishAt=publish_at)
    body = dict(snippet=dict(title=meta["title"], description=meta["description"], tags=meta["tags"],
                             categoryId=meta["categoryId"], defaultLanguage="en", defaultAudioLanguage="ar"),
                status=status, localizations=meta["localizations"])
    req = yt.videos().insert(part="snippet,status,localizations", body=body,
                             media_body=MediaFileUpload(str(vdir / "video.mp4"), chunksize=8 * 1024 * 1024, resumable=True))
    resp = None
    while resp is None:
        prog, resp = req.next_chunk()
        if prog:
            print(f"  {int(prog.progress() * 100)}%", end="\r", flush=True)
    vid = resp["id"]
    print(f"  video id: {vid}")
    yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(vdir / "thumbnail_en.jpg"))).execute()
    names = {"en": "English", "bs": "Bosanski", "de": "Deutsch", "tr": "Türkçe", "sq": "Shqip"}
    for srt in sorted(vdir.glob("subs_*.srt")):
        lang = srt.stem.split("_")[1]
        yt.captions().insert(part="snippet", body=dict(snippet=dict(videoId=vid, language=lang, name=names.get(lang, lang))),
                             media_body=MediaFileUpload(str(srt), mimetype="application/octet-stream")).execute()
    return vid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("surahs", nargs="+", type=int)
    ap.add_argument("--privacy", default="private", choices=["private", "unlisted", "public"])
    ap.add_argument("--publish-at", help="ISO vrijeme zakazane objave, npr. 2026-12-04T17:00:00Z")
    a = ap.parse_args()
    yt = service()
    st = load_state()
    pls = json.loads((ROOT / "output" / "youtube" / "playlists.json").read_text(encoding="utf-8"))
    for n in a.surahs:
        if str(n) in st["videos"]:
            print(f"{n}: već uploadovano ({st['videos'][str(n)]})")
            continue
        print(f"Upload sure {n}...")
        vid = upload(yt, n, a.privacy, a.publish_at)
        st["videos"][str(n)] = vid
        save_state(st)
        for pl in pls:
            if n in pl["surahs"]:
                pid = ensure_playlist(yt, st, pl)
                yt.playlistItems().insert(part="snippet", body=dict(snippet=dict(
                    playlistId=pid, resourceId=dict(kind="youtube#video", videoId=vid)))).execute()


if __name__ == "__main__":
    main()
