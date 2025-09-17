var h1 = document.querySelector("h1");
var text = h1.textContent;
var splittedText = text.split("");
var clutter = "";

splittedText.forEach(letter => {
    clutter += `<span style="display:inline-block;">${letter}</span>`;
});

h1.innerHTML = clutter;

gsap.from("h1 span", { 
    y: 100, 
    opacity: 0,
    duration: 1,
    delay: 0.5,
    stagger: 0.1,
    ease: "power2.out"
});
