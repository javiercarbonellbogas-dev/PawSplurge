// PawSplurge catalogue. Each product: line, names/descriptions (en/es), price in EUR,
// and the Stripe Payment Link. Products without a link show "Coming soon".
// TEST MODE: only the first product has a (test) Stripe link for now.
window.PS_LINES = [
  { id: "self-moving", en: "Toys that move on their own", es: "Juguetes que se mueven solos", icon: "🪶" },
  { id: "home", en: "Pet furniture that matches your home", es: "Muebles que combinan con tu casa", icon: "🛋️" },
  { id: "owners", en: "Little treats for their humans", es: "Detalles para sus humanos", icon: "🎀" },
  { id: "walk", en: "Walks & travel, with style", es: "Paseo y viaje, con estilo", icon: "🌿" }
];

window.PS_PRODUCTS = [
  { id: "feather-wand", line: "self-moving", price: 24.90,
    en: { name: "Self-moving feather wand", desc: "A feather toy that dances by itself, so your cat can hunt even when you're busy." },
    es: { name: "Varita de plumas que se mueve sola", desc: "Un juguete de plumas que baila solo, para que tu gato cace aunque tú estés liado." },
    link: "https://buy.stripe.com/test_7sY7sDako8nC1e43u50Ny00", sample: true },
  { id: "window-hammock", line: "home", price: 32.90,
    en: { name: "Window hammock for cats", desc: "Sunbathing seat that sticks to the window. Holds up to 15 kg." },
    es: { name: "Hamaca de ventana para gatos", desc: "Un mirador al sol que se pega al cristal. Aguanta hasta 15 kg." },
    link: "", sample: true },
  { id: "paw-soap-dish", line: "owners", price: 14.90,
    en: { name: "Cat-paw soap dish", desc: "The cutest way to keep the bathroom tidy. A great small gift." },
    es: { name: "Jabonera con forma de pata", desc: "La forma más mona de tener el baño ordenado. Un buen regalo pequeño." },
    link: "", sample: true },
  { id: "travel-bottle", line: "walk", price: 19.90,
    en: { name: "One-button travel water bottle", desc: "Press, a little bowl fills up; release, the water goes back. No drips in your bag." },
    es: { name: "Botella de paseo con botón", desc: "Pulsas y se llena el cuenquito; sueltas y el agua vuelve. Sin goteos en la mochila." },
    link: "", sample: true }
];
