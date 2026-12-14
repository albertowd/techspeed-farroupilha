# Onboard video

Onboard laps of Farroupilha, for reference while the track is drawn and dressed: the kerbs, the tyre walls, the paint,
the rubber, and the buildings round it. Kept locally only (see `.gitignore`): it is someone else's footage.

| File | What it is |
|---|---|
| `2026-12-05_QBC9zr9jRHQ.webm` | "Kartódromo de Farroupilha RS bonattec", by Eduardo Ribeiro, 5 December 2026: <https://www.youtube.com/watch?v=QBC9zr9jRHQ>. 14:46, 3840 by 2160 at 30 frames a second, picture only (VP9), 2.0 GB. |
| `2026-11-10_acmZCnys6Ak.webm` | "Kart bonattec autódromo Farroupilha-RS", by Eduardo Ribeiro, 10 November 2026: <https://www.youtube.com/watch?v=acmZCnys6Ak>. 8:57, 3840 by 2160 at 29.97, picture only (VP9), 1.1 GB. |
| `2025-05-06_BRbgfomrBlQ.webm` | "[KartGo 13hp] Techspeed Farroupilha - Primeira punição", by Vinícius Blume, 6 May 2025: <https://www.youtube.com/watch?v=BRbgfomrBlQ>. 16:19, 3840 by 2160 at 60, picture only (VP9), 4.0 GB. |
| `2023-10-07_zXD98jhAouE.mp4` | "Treino Kart 21hp - Kartódromo Farroupilha - Sem lastro", by CTessaro71, 7 October 2023: <https://www.youtube.com/watch?v=zXD98jhAouE>. 27:43, 1920 by 1080 at 30, picture only (H.264), 0.8 GB. At night: every light pole, its lamps' colour, and the lit tents and pit building. |
| `2022-09-07_JeDNj847GYg.mp4` | "Drone sobre pista de farroupilha KART Etapa 2021 KRT", by KRT KART RACING TEAM, 7 September 2022: <https://www.youtube.com/watch?v=JeDNj847GYg>. 9:22, 1920 by 1080 at 59.94, picture only (H.264), 0.3 GB. From a drone all round the track: the best picture of its paint, kerbs and light poles, and of the pit building's three steps. |
| `2022-04-12_hFETp_DhlvY.webm` | "1º Encontro da Velha Guarda do Kart da Serra", by Drone-e Imagens Aéreas - FPV, 12 April 2022: <https://www.youtube.com/watch?v=hFETp_DhlvY>. 5:03, 3840 by 2160 at 30, picture only (VP9), 0.5 GB. From a drone: the buildings and what is round the track. |
| `2020-11-06__nYmgHMm2aU.mp4` | "Treino Kart em Farroupilha - Vinicius Nicolini", by Vinicius N., 6 November 2020: <https://www.youtube.com/watch?v=_nYmgHMm2aU>. 9:26, 1280 by 720 at 30, picture only (H.264), 0.15 GB. From the seat, higher than the others: how level the track is. |
| `2018-01-14_faIq6vJDWsw.mp4` | "Kart RD 135 - FKC Farroupilha 2018", by Rafael Cemin Gomes, 14 January 2018: <https://www.youtube.com/watch?v=faIq6vJDWsw>. 8:57, 1920 by 1080 at 29.97, picture only (H.264), 0.3 GB. A fixed camera low on the kart: the pit terrace, the office, the cut behind the paddock. |
| `2014-08-26_gz9liJ_-hno.mp4` | "3ª etapa regional de kart farroupilha kart21 Daniel Prado", by daniel prado, 26 August 2014: <https://www.youtube.com/watch?v=gz9liJ_-hno>. 11:58, 1920 by 1080 at 29.97, picture only (H.264), 0.4 GB. The short layout, as it was painted then. |
| `2011-10-01_5EA_HqFoczY.mp4` | "Matheus Leist OnBoard Farroupilha", by Matt L., 1 October 2011: <https://www.youtube.com/watch?v=5EA_HqFoczY>. 2:24, 1920 by 1080 at 29.97, picture only (H.264), 0.08 GB. A camera fixed on the kart, laps of the long layout: the ground's rises and falls, the bank past the start straight. |

Fetched with a current `yt-dlp` (2026.12.06; an older one could not solve YouTube's challenge, and said the first was
"not available"), with `--js-runtimes node` so YouTube does not cut it off part way:

```sh
yt-dlp --js-runtimes node -f "313/315" -o "%(upload_date>%Y-%m-%d)s_%(id)s.%(ext)s" "https://www.youtube.com/watch?v=<id>"
```

The six with no 4K as H.264 at 1080 lines at most: `-f "bv*[height<=1080][ext=mp4]"`.
