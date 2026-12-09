set terminal pngcairo size 900,650 enhanced font "Arial,14"
set output 'E1.png'
set datafile separator ","
set key autotitle columnhead

set xlabel 'V después de colisión (m)'
set ylabel 'u después de colisión (m)'
#set xrange [-0.5:0.54]
#set ytics add ("0.10" 0.1, "0.20" 0.2)
#set yrange [-0.02:0.22]
set bmargin 6

# Leyenda (sin título dentro del cuadro)
set key at graph 0.97, 0.30 height 0.9
set key box lw 1 lc rgb 'black'

# Pie de figura (cámbialo por el tuyo)
set label "Gráfica 1. Trayectoria de una colisión entre dos esferas de acero, donde la que incide se deja\ncaer desde diferentes ángulos" at screen 0.53, 0.06 center font "Arial,14"

f(x) = m*x + b
fit f(x) 'E.csv' using 4:2 via m, b

# El plot va DESPUÉS de todos los set label y set bmargin
plot keyentry with points ps 0 title "{/Arial=13 θ_0}", \
     'E.csv' using 4:2 with points pt 7 ps 1.0 lc rgb 'dark-magenta' title "{/Arial=12 14.6°}", \
     f(x) title 'Ajuste lineal' with lines linewidth 2


unset label
set output