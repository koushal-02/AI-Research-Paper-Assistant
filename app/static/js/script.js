const dropZone = document.getElementById("dropZone");

const fileInput = document.getElementById("paper");

const filename = document.getElementById("filename");

dropZone.addEventListener("click", () => {

    fileInput.click();

});

fileInput.addEventListener("change", () => {

    if(fileInput.files.length){

        filename.innerHTML="📄 "+fileInput.files[0].name;

    }

});


dropZone.addEventListener("dragover",(e)=>{

    e.preventDefault();

    dropZone.classList.add("drag");

});


dropZone.addEventListener("dragleave",()=>{

    dropZone.classList.remove("drag");

});


dropZone.addEventListener("drop",(e)=>{

    e.preventDefault();

    dropZone.classList.remove("drag");

    fileInput.files=e.dataTransfer.files;

    filename.innerHTML="📄 "+fileInput.files[0].name;

});



const form=document.getElementById("uploadForm");

const loading=document.getElementById("loading");

const loadingText=document.getElementById("loadingText");

form.addEventListener("submit",()=>{

loading.style.display="flex";

const messages=[

"Uploading PDF...",

"Extracting text...",

"Understanding paper...",

"Finding methodology...",

"Generating summary...",

"Preparing dashboard..."

];

let i=0;

setInterval(()=>{

i=(i+1)%messages.length;

loadingText.innerHTML=messages[i];

},1800);

});
const chatForm = document.getElementById("chatForm");

if(chatForm){

chatForm.addEventListener("submit", async function(e){

e.preventDefault();

const question = document.getElementById("question").value;

const chatBox = document.getElementById("chatBox");

chatBox.innerHTML += `
<div class="user-msg">
<b>You:</b> ${question}
</div>
`;

const formData = new FormData();

formData.append("question", question);

const response = await fetch("/chat",{

method:"POST",

body:formData

});

const data = await response.json();

chatBox.innerHTML += `
<div class="ai-msg">
<b>AI:</b> ${data.answer}
</div>
`;

document.getElementById("question").value="";

chatBox.scrollTop = chatBox.scrollHeight;

});

}