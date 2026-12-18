// PawSplurge catalogue.
// images: product photo URLs (from CJ) – the first one is the main photo.
// link:   Stripe Payment Link for buying this product alone (test mode for now).
// sample: true = example product until the real CJ catalogue is loaded.
window.PS_CATS = [
  { id: "play",   en: "Play",             es: "Juego" },
  { id: "home",   en: "Home & Rest",      es: "Casa y descanso" },
  { id: "furniture", en: "Furniture",     es: "Mobiliario" },
  { id: "walk",   en: "Walk & Travel",    es: "Paseo y viaje" },
  { id: "gifts",  en: "For Their Humans", es: "Para sus humanos" }
];

window.PS_PRODUCTS = [
  { id: "feather-wand", cat: "play", price: 24.90, isNew: true, images: [],
    en: { name: "Self-moving feather wand", short: "Interactive toy for cats", desc: "A feather toy that moves on its own in gentle, unpredictable patterns, so your cat can hunt even when you're busy. Rechargeable via USB." },
    es: { name: "Varita de plumas automática", short: "Juguete interactivo para gatos", desc: "Un juguete de plumas que se mueve solo con movimientos suaves e imprevisibles, para que tu gato cace aunque tú estés ocupada. Recargable por USB." },
    link: "https://buy.stripe.com/test_7sY7sDako8nC1e43u50Ny00", sample: true },
  { id: "window-hammock", cat: "home", price: 32.90, isNew: true, images: [],
    en: { name: "Window hammock", short: "Sunny perch for cats", desc: "A sunny lookout that attaches to the window with strong suction cups. Supports up to 15 kg." },
    es: { name: "Hamaca de ventana", short: "Mirador al sol para gatos", desc: "Un mirador al sol que se fija al cristal con ventosas resistentes. Aguanta hasta 15 kg." },
    link: "", sample: true },
  { id: "wall-shelves", cat: "furniture", price: 59.90, isNew: true, images: [],
    en: { name: "Wall shelf set for cats", short: "Solid wood, 3 pieces", desc: "Three solid-wood wall shelves to build a climbing route at home. Includes fixings; each shelf holds up to 10 kg." },
    es: { name: "Set de estantes de pared para gatos", short: "Madera maciza, 3 piezas", desc: "Tres estantes de madera maciza para crear un recorrido de escalada en casa. Incluye herrajes; cada estante aguanta hasta 10 kg." },
    link: "", sample: true },
  { id: "travel-bottle", cat: "walk", price: 19.90, images: [],
    en: { name: "One-touch travel bottle", short: "Water bottle for dogs", desc: "Press to fill the little bowl, release and the water flows back. No drips in your bag." },
    es: { name: "Botella de paseo one-touch", short: "Botella de agua para perros", desc: "Pulsas y se llena el cuenquito; sueltas y el agua vuelve. Sin goteos en el bolso." },
    link: "", sample: true },
  { id: "paw-soap-dish", cat: "gifts", price: 14.90, images: [],
    en: { name: "Paw soap dish", short: "Ceramic, for the bathroom", desc: "A small ceramic soap dish shaped like a paw. A sweet gift for any pet lover." },
    es: { name: "Jabonera huella", short: "Cerámica, para el baño", desc: "Una pequeña jabonera de cerámica con forma de huella. Un regalo bonito para quien adora a su mascota." },
    link: "", sample: true }
];
