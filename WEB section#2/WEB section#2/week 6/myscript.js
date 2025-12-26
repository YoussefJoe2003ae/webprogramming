var x = 0;
function action(){
    x++;
    var alert_tag = document.querySelector(".alert");
    alert_tag.innerText = "Value" + x;
    console.log("Action is", x);
}