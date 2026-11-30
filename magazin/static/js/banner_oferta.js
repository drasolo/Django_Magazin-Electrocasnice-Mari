// Laboratorul 8, Task 3: bannerul „oferta reducere 50%” apare aleator, cu o probabilitate de 30%.
// Math.random() dă un număr între 0 și 1; e sub 0.3 în 30% din cazuri.
const banner = document.getElementById("banner-oferta");
if (banner && Math.random() < 0.3) {
    banner.hidden = false;
}
