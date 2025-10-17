import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import image1 from '../assets/Images/full-stack.png'
import Coursecard from './Coursecard';
function Courses() {

    const [courses,setCourses]=useState([])

    async function getCourses(){

      let res= await fetch("http://127.0.0.1:8000/courses/all")
      let data = await res.json()
      setCourses(data)
    }

    useEffect(()=>{
      getCourses();
    },[])
  
  return (
    <>

    <div className="container course-details " id="course">

    <div className="text-center">

    <h4 className="h3-color" ><i className="fa-solid fa-angle-left fa-xs"></i>Courses<i className="fa-solid fa-angle-right fa-xs"></i> </h4>
    <h1 className="h1-color">All Courses</h1>

    </div>

    <div>
    
     {/* */}
       <div className="row mt-3"  >

       {courses.map((data) => (
              <Coursecard data={data} key={data.id} />
        
        ))}

     </div>
     

     <div className="viewall">
       <a href="#" >View All <i className="fa-solid fa-arrow-right" style={{color: "rgb(102, 148, 248)"}}></i></a>
      </div>

      </div>

      </div> 
      </>
     )
}

export default Courses