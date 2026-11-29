---
title: "SI base units"
---

> [!TLDR]
> Since 2019, the seven SI base units are defined by fixing the exact numerical values of seven defining constants. Each unit follows from one constant, and some also use units that were defined before.

Each definition in the table reads the same way: the constant has a fixed value in SI units, so the unit is the quantity that makes this value come out exactly. For example, $c = 299\,792\,458\,\mathrm{m/s}$ is exact, so $1\,\mathrm{m}$ is the distance that light travels in $1/299\,792\,458\,\mathrm{s}$. The definitions build on each other: the metre uses the second, the kilogram uses the second and the metre, the ampere uses the second, and the kelvin and the candela use the kilogram, the metre, and the second (through $\mathrm{J}$ and $\mathrm{W}$). The mole uses no other unit.

| SI-Unit | Dimension                 | Derivation                                                                                         |
| ------- | ------------------------- | -------------------------------------------------------------------------------------------------- |
| s       | Time                      | $1\,\mathrm{s} = \frac{9\,192\,631\,770}{\Delta\nu_{\mathrm{Cs}}}$                                 |
| m       | Length                    | $1\,\mathrm{m} = \frac{c}{299\,792\,458} \cdot 1\,\mathrm{s}$                                      |
| kg      | Mass                      | $1\,\mathrm{kg} = \frac{h}{6.626\,070\,15 \times 10^{-34}} \cdot 1\,\mathrm{m^{-2}\,s}$            |
| A       | Electric Current          | $1\,\mathrm{A} = \frac{e}{1.602\,176\,634 \times 10^{-19}} \cdot 1\,\mathrm{s^{-1}}$               |
| K       | Thermodynamic Temperature | $1\,\mathrm{K} = \frac{1.380\,649 \times 10^{-23}}{k} \cdot 1\,\mathrm{J}$                         |
| mol     | Amount of Substance       | $1\,\mathrm{mol} = \frac{6.022\,140\,76 \times 10^{23}}{N_A}$                                      |
| cd      | Luminous Intensity        | $1\,\mathrm{cd} = \frac{K_{\mathrm{cd}}}{683} \cdot 1\,\mathrm{W\,sr^{-1}}$ (at $540 \times 10^{12}\,\mathrm{Hz}$) |


| Constant                 | Description                     | Definition                                                                       |
| ------------------------ | ------------------------------- | -------------------------------------------------------------------------------- |
| $\Delta\nu_{\mathrm{Cs}}$ | Caesium hyperfine frequency     | $\Delta\nu_{\mathrm{Cs}} = 9\,192\,631\,770\,\mathrm{Hz}$                        |
| $c$                      | Speed of Light                  | $c = 299792458 \,\mathrm{\frac{m}{s}}$                                           |
| $h$                      | Planck's constant               | $h = 6.62607015 \times 10^{-34}\, \mathrm{J\,s}$, $ℏ = \frac{h}{2\pi}$           |
| $e$                      | Elementary charge               | $e = 1.602176634 \times 10^{-19}\,\mathrm{C}$                                    |
| $k$                      | Boltzmann's constant            | $k = 1.380649 \times 10^{-23}\,\mathrm{\frac{J}{K}}$                             |
| $N_A$                    | Avogadro's constant             | $N_A = 6.02214076 \times 10^{23}\,\mathrm{\frac{1}{mol}}$                        |
| $K_{\mathrm{cd}}$        | Luminous efficacy (540 THz)     | $K_{\mathrm{cd}} = 683\,\mathrm{\frac{lm}{W}}$                                   |
## Sources

- [The number of fundamental constants from a spacetime-based perspective](https://www.nature.com/articles/s41598-024-71907-0)
