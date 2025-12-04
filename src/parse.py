import requests
from bs4 import BeautifulSoup
from datetime import datetime
import re
from links import (VOYAGER,
                    RFC_1149,
                    UNICODE,
                    BITCOIN,
                    ICBN) 

    
def get_voyager_date() -> str:
    """Возвращает дату запуска Voyager 1 в формате YYYYMMDD."""
    session = requests.Session()
    resp = session.get(VOYAGER, timeout=20)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    label = soup.find(lambda tag: tag.name == "div" and tag.get_text(strip=True).upper() == "LAUNCH")
    if not label:
        raise ValueError("Нет блока LAUNCH")

    neighbor = label.find_next(lambda tag: tag.name == "div" and tag.get_text(strip=True))
    if not neighbor:
        raise ValueError("Нет даты рядом с LAUNCH")
    raw = neighbor.get_text(strip=True)
    clean = raw.replace(",", "").replace("Sept.", "Sep").strip()
    dt = datetime.strptime(clean, "%b %d %Y")
    return dt.strftime("%Y%m%d")

    


def get_rfc1149_date() -> str:
    """Возвращает дату публикации RFC 1149 в формате YYYYMMDD."""
    session = requests.Session()
    resp = session.get(RFC_1149, timeout=20)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    span = None
    for s in soup.find_all("span", class_="grey"):
        if "1990" in s.get_text():
            span = s
            break
    if not span:
        raise ValueError("Нет блока с датой")
    raw = span.get_text(" ", strip=True)
    match = re.search(r"\b(\d{1,2}\s+[A-Za-z]+\s+\d{4})\b", raw)
    if not match:
        raise ValueError("Не удалось найти дату")
    dt = datetime.strptime(match.group(1), "%d %B %Y")
    return dt.strftime("%Y%m%d")


def get_brain_codepoint() -> str:
    """Возвращает кодпоинт эмодзи 🧠 в формате HEX без 'U+'."""
    session = requests.Session()
    resp = session.get(UNICODE, timeout=40)
    resp.raise_for_status()
    text = resp.text

    for line in text.splitlines():
        if "🧠" in line or "brain" in line:
            match = re.search(r"U\+([0-9A-Fa-f]+)", line)
            if not match:
                raise ValueError("Нашёл строку с мозгом, но не смог вытащить кодпоинт")
            code = match.group(1)
            return code.upper()
    raise ValueError("Не нашёл строку с эмодзи 🧠 в emoji-ordering.txt")


def get_btc_genesis_date() -> str:
    """Возвращает дату генезис-блока Bitcoin в формате YYYYMMDD."""
    session = requests.Session()
    resp = session.get(BITCOIN, timeout=20)
    resp.raise_for_status()
    text = resp.text
    m = re.search(r"block\.nTime\s*=\s*(\d+);", text)
    if not m:
        raise ValueError("Не нашёл nTime в исходниках")
    ts = int(m.group(1))
    dt = datetime.utcfromtimestamp(ts)
    return dt.strftime("%Y%m%d")




def get_kr2_isbn10() -> str:
    """Возвращает ISBN-10 второго издания K&R без дефисов."""
    session = requests.Session()
    resp = session.get(ICBN, timeout=20)
    resp.raise_for_status()
    html = resp.text
    for m in re.findall(r"\b(\d{10})\b", html):
        if not m.startswith("978"):
            return m
    raise ValueError("Не удалось найти ISBN-10")
