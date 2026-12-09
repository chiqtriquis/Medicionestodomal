set terminal pngcairo size 1800,650 enhanced font "Arial,14"
set output 'velocidad.png'
set datafile separator ","
set key autotitle columnhead

set multiplot layout 1,2

set xlabel 'Velocidad horizontal (m/s)'
set ylabel 'Tiempo (s)'
set xrange [0.02:0.32]
unset ytics
set ytics autofreq
set ytics add ("2.0" -2, "-1.0" -1)
set xtics add ("0.10" 0.1, "0.20" 0.2, "0.30" 0.3)
set yrange [-2.24:0.1]
set bmargin 6

# Leyenda (sin título dentro del cuadro)
set key at graph 0.97, 0.96 height 0.9
set key box lw 1 lc rgb 'black'

# Pie de figura (cámbialo por el tuyo)
set label "Gráfica 4. Velocidad horizontal en función del tiempo de una colisión entre dos esferas de\nacero donde la que incide se deja caer desde un ángulo de 56.2°" at screen 0.265, 0.06 center font "Arial,14"

# El plot va DESPUÉS de todos los set label y set bmargin
plot '50A.csv' using 1:4 with points pt 7 ps 1.0 lc rgb 'orange-red' title "Esfera incidente",\
     '50A.csv' using 1:11 with points pt 7 ps 1.0 lc rgb 'sea-green' title "Esfera receptora",\
     ( -363.8067 * sin(0.0195 * x + (0.0006)) ) lw 2 notitle,\
     ( -4.8971 * sin(1.4278 * x + (2.6260)) ) lw 2 notitle

set xlabel 'Velocidad vertical (m/s)'
set ylabel 'Tiempo (s)'
unset ytics
set ytics autofreq
set ytics add ("-1.0" -1, "1.0" 1)
set xrange [-0.02:0.32]
set xtics add ("0.10" 0.1, "0.20" 0.2, "0.30" 0.3)
set yrange [-1.38:1.7]
set bmargin 6

# Leyenda (sin título dentro del cuadro)
set key at graph 0.97, 0.96 height 0.9
set key box lw 1 lc rgb 'black'

# Pie de figura (cámbialo por el tuyo)
set label "Gráfica 5. Velocidad vertical en función del tiempo de una colisión entre dos esferas de\nacero donde la que incide se deja caer desde un ángulo de 56.2°" at screen 0.77, 0.06 center font "Arial,14"

# El plot va DESPUÉS de todos los set label y set bmargin
plot '50A.csv' using 1:5 with points pt 7 ps 1.0 lc rgb 'orange-red' title "Esfera incidente",\
     '50A.csv' using 1:12 with points pt 7 ps 1.0 lc rgb 'sea-green' title "Esfera receptora",\
     ( -1.0479 * sin(2 * 3.9327 * x + 2 * (0.1973)) ) lw 2 notitle,\
     ( -0.9483 * sin(2 * 4.2314 * x + 2 * (1.5713)) ) lw 2 notitle


unset multiplot
unset label
set output