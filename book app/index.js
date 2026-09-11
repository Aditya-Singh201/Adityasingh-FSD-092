function Book(){
    const image = React.createElement("img",{src:"",width:"100px",height:"100px"},null);
    const title = React.createElement ("h2",{style:{color:"red"}},"Title:ReactJS");
    const price = React.createElement("h2",{style:{color:"blue"}},"Price: 1000");
    const btn = React.createElement ("button",{onClick:()=>{alert("Added to cart")}},"Add to Cart");
    const div = React.createElement("div",{className:"book"},image,title,price,btn);
    return div;
}
const bookdata = [
    {image:"",title:"nodeJS",price:1000},
    {image:"",title:"Vue.js",price:800},
    {image:"",title:"Angular",price:1200}
]
function App(){
    const bookstore = bookdata.map((book)=>{
        return Book(book);
    }).join("");
    const div = React.createElement("div",{className:"bookstore"},[...bookstore])
    return div;
}

const parent = document.getElementById("root");
const root = ReactDOM.createRoot(parent);
root.render(App());