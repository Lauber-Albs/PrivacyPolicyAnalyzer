// On click event for side bar links
// NOT FUNCTIONING CORRECTLY!!!!
function redirect(navlink) {
    // alert(navlink.getAttribute('class'));
    switch(navlink.getAttribute('class')) {
        case "side-bar-menu-items1":
            window.location.href = "/";
            break;
        case "side-bar-menu-items2":
            let element = document.getElementById("#about");

            element.scrollIntoView({
              behavior: "smooth",
              block: "start",
              inline: "nearest"
            });
            break;
        case "side-bar-menu-items3":
            let element = document.getElementById("#feedback");

            element.scrollIntoView({
              behavior: "smooth",
              block: "start",
              inline: "nearest"
            });
            break;
    }
}


  document.getElementsByClassName("collapse-indicator").style.transform = "rotateX(90deg)";