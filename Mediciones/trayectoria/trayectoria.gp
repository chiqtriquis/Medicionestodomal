set terminal pngcairo size 900,650 enhanced font "Arial,14"
set output 'trayectoria.png'
set datafile separator ","
set key autotitle columnhead

set xlabel 'Posición horizontal (m)'
set ylabel 'Posición vertical (m)'
set xrange [-0.5:0.54]
set ytics add ("0.10" 0.1, "0.20" 0.2)
set yrange [-0.02:0.22]
set bmargin 6

# Leyenda (sin título dentro del cuadro)
set key at graph 0.97, 0.30 height 0.9
set key box lw 1 lc rgb 'black'

# Pie de figura (cámbialo por el tuyo)
set label "Gráfica 1. Trayectoria de una colisión entre dos esferas de acero, donde la que incide se deja\ncaer desde diferentes ángulos" at screen 0.53, 0.06 center font "Arial,14"

# El plot va DESPUÉS de todos los set label y set bmargin
plot keyentry with points ps 0 title "{/Arial=13 θ_0}", \
     '15A.csv' using 2:3 with points pt 7 ps 1.0 lc rgb 'dark-magenta' title "{/Arial=12 14.6°}", \
     '25A.csv' using 2:3 with points pt 7 ps 1.0 lc rgb 'sea-green' title "{/Arial=12 26.6°}", \
     '35A.csv' using 2:3 with points pt 7 ps 1.0 lc rgb 'orange-red' title "{/Arial=12 37.6°}", \
     '45A.csv' using 2:3 with points pt 7 ps 1.0 lc rgb 'dark-goldenrod' title "{/Arial=12 50.5°}", \
     '15A.csv' using 9:10 with points pt 7 ps 1.0 lc rgb 'dark-magenta' notitle, \
     '25A.csv' using 9:10 with points pt 7 ps 1.0 lc rgb 'sea-green' notitle, \
     '35A.csv' using 9:10 with points pt 7 ps 1.0 lc rgb 'orange-red' notitle, \
     '45A.csv' using 9:10 with points pt 7 ps 1.0 lc rgb 'dark-goldenrod' notitle

unset label
set output