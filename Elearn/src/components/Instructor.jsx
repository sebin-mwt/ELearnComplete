import React, { useEffect, useState } from 'react'
import Instructorcard from './Instructorcard'

// const instructorDetails=[{
//   id:1,inst_name:"Abhishek Manoj",role:"Full Stack",
//   imgs:"https://images.unsplash.com/photo-1633332755192-727a05c4013d",
//   mail:"mailto:someone@example.com",fbook:"https://www.facebook.com/",insta:"https://www.instagram.com/"
// },
// {
//   id:2,inst_name:"Rahul T R",role:"Full Stack Developer",
//   imgs:"https://images.unsplash.com/photo-1438761681033-6461ffad8d80",
//   mail:"mailto:someone@example.com",fbook:"https://www.facebook.com/",insta:"https://www.instagram.com/"
// },
// {
//   id:3,inst_name:"Yadhu K",role:"Graphic Designer",
//   imgs:"https://images.unsplash.com/photo-1530268729831-4b0b9e170218",
//   mail:"mailto:someone@example.com",fbook:"https://www.facebook.com/",insta:"https://www.instagram.com/"
// },
// {
//   id:4,inst_name:"Jissmon Raju",role:"Social Media",
//   imgs:"https://images.unsplash.com/photo-1603415526960-f7e0328c63b1",
//   mail:"mailto:someone@example.com",fbook:"https://www.facebook.com/",insta:"https://www.instagram.com/"
// },
// ]

function Instructor() {

  const [instructorDetails,setInstructor]=useState([])

    async function getInstructor() {

        try{
        let res= await fetch("http://127.0.0.1:8000/tutor")
        const data= await res.json()

        setInstructor(data);
       }
      
       catch(error){

          throw error
       }      
    
    }

    useEffect(()=>{
      getInstructor();
    },[]);

  return (
    <>
    <div className="container mt-5" id="instructor">
  
    <div className="text-center">

      <h4 className="h3-color">
        <i className="fa-solid fa-angle-left fa-xs"></i> Instructor
        <i className="fa-solid fa-angle-right fa-xs"></i>
      </h4>

      <h1 className="h1-color">Our Instructors</h1>

    </div>

    <div className="row gx-0 gy-2 justify-content-center">

      {instructorDetails.map((data)=>(
        <div className="col-lg-2 col-sm-5 col-md-4 col-10 text-center p-0" key={data.id}>
          
          <Instructorcard data={data} ></Instructorcard>
        </div>
      ))}

  </div>
</div>
    </>
  )
}

export default Instructor