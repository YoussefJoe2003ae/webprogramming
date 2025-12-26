function valid(){
    var fields = document.querySelectorAll("input");
    if(fields[0].value === ""){
        alert("Please enter your username");
    }
    if(fields[1].value == ""){
        alert("Please enter your password");
    }
}