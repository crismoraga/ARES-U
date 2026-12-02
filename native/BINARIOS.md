# Binarios precompilados (Windows x64)

Para que el proyecto se pueda ejecutar sin compilar, se incluyen:

| Archivo | Qué es |
|---|---|
| `build_multi/ares_mgba_multi.dll` | núcleo de mGBA (GB/GBC/GBA) + `multi/ares_mgba_multi.c`, con reloj fijado para reproducibilidad |
| `build/ares_mgba.dll` | núcleo de mGBA (GBA) + `ares_mgba.c` |
| `*/libwinpthread-1.dll` | runtime de MinGW-w64 |

Compilados con MinGW-w64 desde [mGBA](https://github.com/mgba-emu/mgba) en el commit
`26b7884bc25a5933960f3cdcd98bac1ae14d42e2`. mGBA se distribuye bajo la Mozilla Public License 2.0; su código fuente
está en el enlace anterior. Para recompilar, ver la sección *Instalación* del README.
