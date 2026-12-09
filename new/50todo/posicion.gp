set terminal pngcairo size 1800,650 enhanced font "Arial,14"
set output 'posicion.png'
set datafile separator ","
set key autotitle columnhead

set multiplot layout 1,2

set xlabel 'Posición horizontal (m)'
set ylabel 'Tiempo (s)'
set xrange [-0.02:0.32]
set ytics add ("" -0.5, "" -0.3, "" -0.1, "" 0.1, "" 0.3, "" 0.5)
set xtics add ("0.10" 0.1, "0.20" 0.2, "0.30" 0.3)
#set yrange [-0.02:0.22]
set bmargin 6

# Leyenda (sin título dentro del cuadro)
set key at graph 0.97, 0.96 height 0.9
set key box lw 1 lc rgb 'black'

# Pie de figura (cámbialo por el tuyo)
set label "Gráfica 2. Posición horizontal en función del tiempo de una colisión entre dos esferas de\nacero donde la que incide se deja caer desde un ángulo de 56.2°" at screen 0.265, 0.06 center font "Arial,14"

# El plot va DESPUÉS de todos los set label y set bmargin
plot '50A.csv' using 1:2 with points pt 7 ps 1.0 lc rgb 'orange-red' title "Esfera incidente",\
     '50A.csv' using 1:9 with points pt 7 ps 1.0 lc rgb 'sea-green' title "Esfera receptora",\
     (0.4480 * cos(4.6555 * x + (0.0049))) notitle,\
     (0.4540 * cos(4.5420 * x + (1.6184))) notitle

set xlabel 'Posición vertical (m)'
set ylabel 'Tiempo (s)'
#set xrange [-0.02:0.32]
set ytics add ("0.20" 0.2, "0.10" 0.1)
#set xtics add ("0.10" 0.1, "0.20" 0.2, "0.30" 0.3)
set yrange [-0.02:0.27]
set bmargin 6

# Leyenda (sin título dentro del cuadro)
set key at graph 0.97, 0.96 height 0.9
set key box lw 1 lc rgb 'black'

# Pie de figura (cámbialo por el tuyo)
set label "Gráfica 3. Posición vertical en función del tiempo de una colisión entre dos esferas de\nacero donde la que incide se deja caer desde un ángulo de 56.2°" at screen 0.77, 0.06 center font "Arial,14"

# El plot va DESPUÉS de todos los set label y set bmargin
plot '50A.csv' using 1:3 with points pt 7 ps 1.0 lc rgb 'orange-red' title "Esfera incidente",\
     '50A.csv' using 1:10 with points pt 7 ps 1.0 lc rgb 'sea-green' title "Esfera receptora",\
     (0.2694 * (cos(3.8919 * x + (0.1993)))**2 + (-0.0118)) notitle,\
     (0.2256 * (cos(4.2020 * x + (1.5875)))**2 + (-0.0021)) notitle

unset multiplot
unset label
set output