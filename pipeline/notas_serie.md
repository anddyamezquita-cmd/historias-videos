# No lo cuentes de noche: reglas de la serie
- SIEMPRE: la miniatura va al inicio del video (miniatura_inicio.sh) para que Facebook la tome como portada.
- Vertical 1080x1920, 30 fps, objetivo 1:30 y nunca más de 90 s (límite de Reels).
- Ganchos: amenaza en el primer segundo, promesa para el final, giro a mitad, pregunta en comentarios y cierre en bucle ("Y recuerda:").
- Voz: Piper es_ES-davefx-medium con fonemas es-419, unas 180 palabras/min. Fuentes: Montserrat y Noto Sans JP.
- Miniatura: arriba X roja, franja con título amarillo, abajo check verde.
- Verificar la historia con fuentes y contar como "una versión" lo no documentado.
- Frecuencia (pedida por el usuario): 2 videos DIARIOS. Horas: 11:00 y 19:30 America/Santo_Domingo (elegidas por el usuario).

## Primera semana (11:00 / 19:30)
1. Japón: Kuchisake-onna (HECHO) / México: La Llorona (HECHO)
2. Rep. Dominicana: La Ciguapa / Corea del Sur: el ventilador que mata
3. Venezuela: El Silbón / España: la chica de la curva
4. EE. UU.: la autoestopista de Chicago / Colombia: La Patasola
5. Rusia: la Volga negra / Guatemala: La Siguanaba
6. Brasil: la rubia del baño / Filipinas: la Dama Blanca de Balete Drive
7. Chile: El Caleuche / Argentina: la Luz Mala

## Plan aprobado por el usuario (27 dic 2026)
- 2 videos diarios desde el 28 dic; calendario y estado en `calendario.json`.
- Al pasar 6 días (2 ene, tras el último video) está autorizado crear los nuevos y programarlos para la semana siguiente.
- No publicar NUNCA esta serie en «Cosas que pasan» ni en «Lo viste en el mapa».

## Reconstruir el motor (episodios 3 en adelante)
Carpeta de trabajo con venv `v` (skia-python 144, faster-whisper, piper-tts, librosa, scipy, soundfile, pillow; apt libegl1 libgl1 ffmpeg).
Voz: huggingface.co/rhasspy/piper-voices es_ES-davefx-medium con `lat.json` en `voices/`. Whisper en `wm/`.
Archivos de `motor/` en la raíz; una carpeta por episodio con script.json, new.py y cover.py, y enlaces a fonts, voices, wm y v.
Orden: takes.sh (voz y tiempos), run.sh (escenas, hoja de contacto, portada, mezcla), render1.py k 4, fin.sh (une y pone la miniatura).
- Los videos se dejan programados directamente en Facebook (create_video_post con scheduled_publish_time); las tareas diarias de publicación están apagadas.

## Tanda 2 (episodios 7 a 12: 31 dic, 1 y 2 ene)
- 07 Colombia La Patasola; 08 Polonia La Volga negra (NO Rusia: los folcloristas la situan en Polonia; evitar variantes antisemitas); 09 Guatemala La Siguanaba; 10 EE. UU. Resurrection Mary; 11 Brasil La rubia del bano (los historiadores no confirman que sea Maria Augusta); 12 Filipinas Balete Drive (la "confesion" del periodista tampoco esta probada).
- Sin usar todavia: Chile El Caleuche, Argentina La Luz Mala.
- Escenarios nuevos en motor/lib.py (final del archivo): pata, volga, volgaf, carwin, blocks, alley, tanque, siguanaba, horsehead, cliff, ship, ball, gate, bath, mansion, balete, balroad, taxi, rmirror. Sonidos nuevos en mixg.py: moo, chop, tick, ting, bell, creak, flush, fire, waves.
- Tomas: voz2.sh ep 1.07 a|b en paralelo, al2.sh ep_a, copiar la mejor a ep/. OJO: cue(escena,palabra,n) ignora mayusculas ("Los" tambien cuenta "los"): revisar n.

## Avisos al usuario (pedido 28 dic)
Al publicar o programar, NO mandar resumen largo ni tablas: una sola linea ("Listo, programados hasta el dia X"). Solo anadir algo si hubo un fallo o si necesita hacer algo.
