function valid(){
    var fields = document.querySelectorAll("input");
    if(fields[0].value === "" ){
        alert("Name must be filled out");
    }
    if(fields[1].value === "" ){
        alert("Password is required");
    }
}