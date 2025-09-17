window.addEventListener("wheel", (dets) => {
    if(dets.deltaY > 0) {
        gsap.to("#marque", {
            x: "-200%",
            delay: 0.5,
            duration: 10,
            repeat: -1,
            ease: "none"
        })

        gsap.to("#marque img", {
            rotate: "180deg",
        })
    } else {
        gsap.to("#marque", {
            x: "0%",
            delay: 0.5,
            duration: 10,
            repeat: -1,
            ease: "none"
        })
        gsap.to("#marque img", {
            rotate: "0deg",
        })
    }
})
