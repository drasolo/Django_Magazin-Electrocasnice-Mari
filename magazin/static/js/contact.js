// Comportamentul din pagina de contact (laboratorul 5, Task 3).
// Toate verificările se repetă la server: scriptul doar ajută utilizatorul.

const form = document.getElementById("form-contact");

// (0.2) Contorul de cifre de lângă CNP
const cnp = document.getElementById("id_cnp");
const contor = document.getElementById("contor-cnp");
function actualizeazaContor() {
    const cifre = cnp.value.replace(/\D/g, "").length;
    contor.textContent = `${cifre}/13 cifre`;
}
cnp.addEventListener("input", actualizeazaContor);

// (0.35) Imaginile apar pe rând: a doua după ce s-a ales prima, a treia după a doua
const campuriImagine = [1, 2, 3].map((i) => document.getElementById(`camp-imagine${i}`));
const inputuriImagine = [1, 2, 3].map((i) => document.getElementById(`id_imagine${i}`));
const mesajMaxim = document.getElementById("maxim-imagini");
function actualizeazaImagini() {
    for (let i = 1; i < 3; i++) {
        campuriImagine[i].hidden = inputuriImagine[i - 1].files.length === 0;
    }
    mesajMaxim.hidden = inputuriImagine[2].files.length === 0;
}
inputuriImagine.forEach((input) => input.addEventListener("change", actualizeazaImagini));

// (0.2) Butonul de trimitere e blocat până se bifează acordul GDPR
const acord = document.getElementById("id_acord_gdpr");
const trimite = document.getElementById("trimite");
function actualizeazaButon() {
    trimite.disabled = !acord.checked;
}
acord.addEventListener("change", actualizeazaButon);

// (0.3) Departamentele se schimbă după tipul mesajului, pe baza legăturilor din bază
const departamentePeTip = JSON.parse(document.getElementById("departamente-pe-tip").textContent);
const tip = document.getElementById("id_tip_mesaj");
const departament = document.getElementById("id_departament");
function actualizeazaDepartamente() {
    const permise = departamentePeTip[tip.value] || [];
    for (const optiune of departament.options) {
        if (optiune.value === "") continue; // „neselectat” rămâne mereu
        optiune.hidden = !permise.includes(Number(optiune.value));
    }
    if (departament.selectedOptions[0]?.hidden) departament.value = "";
}
tip.addEventListener("change", actualizeazaDepartamente);

// La reset, câmpurile se golesc după evenimentul reset, deci actualizăm după el
form.addEventListener("reset", () => setTimeout(toate, 0));

function toate() {
    actualizeazaContor();
    actualizeazaImagini();
    actualizeazaButon();
    actualizeazaDepartamente();
}
toate();
