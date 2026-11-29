# 🌙 Lunar Calendar (음력 달력)

음력 날짜·간지·24절기·공휴일/기념일을 한 화면에 보여 주는 한국형 달력 PWA입니다.
**by 이성현**

- 홈 화면에 설치해 앱처럼 전체 화면으로 씁니다. (안드로이드 크롬/삼성 인터넷 → 메뉴 → "홈 화면에 추가")
- 한 번 열어 두면 인터넷이 없어도 열립니다. (서비스 워커가 앱 파일을 캐시)
- 달력은 보기 전용입니다. 음력·간지·24절기·공휴일 확인에 집중하며, 일정을 저장하지 않습니다.
- 표시 설정(음력·절기·공휴일 토글)만 그 기기의 브라우저 저장소(localStorage)에 저장되고 서버로 보내지 않습니다.

## 주소

https://abcshlee-blip.github.io/lunar-calendar/

## 파일

| 파일 | 설명 |
| --- | --- |
| `index.html` | 앱 본체 (음력 변환·간지·24절기·공휴일 로직) |
| `manifest.webmanifest` | PWA 설치 정보 (이름, 아이콘, 테마 색) |
| `sw.js` | 오프라인 캐시 (서비스 워커) |
| `vendor/tailwindcss-3.4.17.js` | 화면 스타일용 Tailwind (오프라인에서도 동작하도록 저장소에 포함, MIT) |
| `icon-192.png` `icon-512.png` `icon-maskable-512.png` `apple-touch-icon.png` | 아이콘 |
| `make_icons.py` | 아이콘 다시 만들기 (`python3 make_icons.py`) |

## 수정할 때

`index.html` 을 고친 뒤 `sw.js` 의 `CACHE` 이름을 `lunar-calendar-v3` 처럼 올리면
설치된 기기도 새 화면을 받습니다. (페이지는 네트워크 우선이라 인터넷이 있으면 바로 반영됩니다.)
