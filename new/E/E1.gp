set terminal pngcairo size 900,650 enhanced font "Arial,14"
set output 'E1.png'
set datafile separator ","
set key autotitle columnhead

set xlabel 'V esfera incidente antes de colisión (m/s)'
set ylabel 'V esfera receptora después de colisión (m/s)'
#set xrange [-0.5:0.54]
set ytics add ("" -2, "" -1.6, "" -1.2, "" -0.8 )
set xtics add ("" -2.2, "" -1.8, "" -1.4, "" -1.2, "" -1, "" -0.6 )
set yrange [-2.38:-0.54]
set bmargin 6

# Leyenda (sin título dentro del cuadro)
set key at graph 0.97, 0.30 height 0.9
set key box lw 1 lc rgb 'black'
unset key

# Pie de figura (cámbialo por el tuyo)
set label "Gráfica 8. Velocidad de esfera receptora después de colisión en función de velocidad de esfera\nincidente antes de colisión, correspondiente al choque entre dos esferas de acero" at screen 0.53, 0.06 center font "Arial,14"

f(x) = m*x + b
fit f(x) 'E.csv' using 4:2 via m, b

# El plot va DESPUÉS de todos los set label y set bmargin
plot 'E.csv' using 4:2 with points pt 7 ps 1.0 lc rgb 'dark-magenta' notitle, \
     f(x) with lines linewidth 2 notitle,\


unset label
set output