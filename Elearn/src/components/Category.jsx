import React, { useEffect, useState } from 'react'
import Categorycard from './Categorycard'
// import image1 from '../assets/Images/full-stack.png'
// import image2 from '../assets/Images/graphic_design.jpg'
// import image3 from '../assets/Images/mathss.jpg'
// import image4 from '../assets/Images/spoken_english.jpg'

// const courseCategory=[{
//   id:1,catgry:"Full Stack",courses:"12 courses",imgs:image1,
// },
// {
//   id:2,catgry:"Graphic Design",courses:"7 courses",imgs:image2,
// },
// {
//   id:3,catgry:"Maths",courses:"8 courses",imgs:image3,
// },
// {
//   id:4,catgry:"Spoken English",courses:"12 courses",imgs:image4,
// }]

function Category() {

  const [courseCategory,setCourseCategory]=useState([])

  async function getCategory(){

    let res = await fetch("http://127.0.0.1:8000/course/category")

    let data = await res.json()

    setCourseCategory(data)

  }

  useEffect(()=>{
    getCategory();
  },[])

  return (
    <>

      <div className="categoryy container" id="category">
      <div className="text-center mb-4">
        <h4 className="h3-color">
          <i className="fa-solid fa-angle-left fa-xs"></i> Categories
          <i className="fa-solid fa-angle-right fa-xs"></i>
        </h4>

        <h1 className="h1-color">Course Category</h1>
      </div>

      <div className="row g-4 ">

          {courseCategory.map((data)=>(
            <div className='col-lg-3 col-md-6 col-sm-12'  key={data.id}>
               <Categorycard details={data}> </Categorycard>
             </div>
          ))} 
      </div>
    </div>
    </>
  )
}

export default Category