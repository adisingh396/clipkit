from urllib.parse import parse_qs, urlparse


def video_id_from_url(url: str) -> str | None:
    parsed = urlparse(url)
    host = parsed.hostname or ""
    parts = parsed.path.strip("/").split("/")
    if host in ("youtu.be", "www.youtu.be") and len(parts) == 1:
        return parts[0] or None
    if host == "youtube.com" or host.endswith(".youtube.com"):
        if parts == ["watch"]:
            return parse_qs(parsed.query).get("v", [None])[0]
        if len(parts) == 2 and parts[0] in ("shorts", "embed", "live"):
            return parts[1] or None
    if host in ("youtube-nocookie.com", "www.youtube-nocookie.com"):
        if len(parts) == 2 and parts[0] == "embed":
            return parts[1] or None
    return None
