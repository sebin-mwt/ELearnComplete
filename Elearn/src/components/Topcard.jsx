import React, { useState,useEffect } from 'react'
import TopcardTemp from './TopcardTemp'
import { data } from 'react-router-dom'

// const cardData = [
//   {
//     id: 1,iconClass: "fa-solid fa-user fa-2xl",iconColor: "#6ae2ba",
//     cname: "Instructor",crdtxt: "Some quick example text to build on the card title and make up the bulk of the card’s content."
//   },
//   {
//     id: 2,iconClass: "fa-solid fa-globe fa-2xl",iconColor: "#6ae2ba",cname: "Online Classes",
//     crdtxt: "Some quick example text to build on the card title and make up the bulk of the card’s content."
//   },
//   {
//     id: 3,iconClass: "fa-solid fa-book fa-2xl",iconColor: "#6ae2ba",cname: "Book Library",
//     crdtxt: "Some quick example text to build on the card title and make up the bulk of the card’s content."
//   }
// ];



function Topcard() {


  const[cardData, setCardData]= useState([])


  async function getTopCards(){

  let res = await fetch("http://127.0.0.1:8000/topcard");
  const data = await res.json();
  setCardData(data);

  } 

  useEffect(()=> {
    getTopCards();
  },[]);


  return (
  <>
    <div className="container">
    <div className="row mt-5 mb-5">

      
      {cardData.map((data)=>(

        <div className="col-lg-4 col-md-6 col-sm-12 mt-md-2 mt-sm-2" key={data.id}> 

          <TopcardTemp data={data}></TopcardTemp>

        </div>
        ))}

    </div>
    </div>

  </>
  )
}

export default Topcard