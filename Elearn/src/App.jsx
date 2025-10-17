import React from "react";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Carousel from "./components/Carousel";
import Topcard from "./components/Topcard";
import About from "./components/About";
import Category from "./components/Category";
import Courses from "./components/Courses";
import Instructor from "./components/Instructor";
import Footer from "./components/Footer";
import Register from "./components/Register";
import Login from "./components/Login";
// import image1 from './assets/Images/full-stack.png'

// let courseList=[{
//   id:1,title:"Python Full Stack",img:"https://images.unsplash.com/photo-1526379095098-d400fd0bf935",
//   des:"Full Stack involves building frontend and backend parts of web applications, using python, django, react and SQL.",
//   duration:"6 months",price:10,author:"John Doe"
//  },
//   {
//     id:2,title:"Java Full Stack",img:"https://images.unsplash.com/photo-1542831371-29b0f74f9713",
//   des:"Full Stack involves building frontend and backend parts of web applications,using Java,springboot,react and SQL.",
//   duration:"5 months",price:12,author:"Abhishek Manoj"
//   },
//   {
//   id:3,title:"MEARN Stack",img:"https://images.unsplash.com/photo-1571171637578-41bc2dd41cd2",
//   des:"Full Stack involves building frontend and backend parts of web applications,using Javascript,angular and Mongo.",
//   duration:"6 months",price:10,author:"Rahul T R"
//   },
//   {
//   id:4,title:".NET Full Stack",img:image1,
//   des:"Full Stack involves building frontend and backend parts of web applications,using c#,larvel, react and sql.",
//   duration:"6 months",price:10,author:"Ajay R"
//   },
//    {
//     id: 5,title: "PHP",img: "https://images.unsplash.com/photo-1599507593548-0187ac4043c6",author: "Yedhu K",
//     des: "PHP is a server-side scripting language used to build dynamic and interactive web applications.",
//     duration: "7 months",price: 10,
//   },
//   {
//     id: 6,title: "Video Editing",img: "https://plus.unsplash.com/premium_photo-1679079455733-3f80a3b82f01",author: "Jissmon R",
//     des: "Video editing involves cutting, arranging, and enhancing video clips to create professional, polished visual content.",
//     duration: "5 months",price: 12,
//   },
//   {
//     id: 7,title: "Animation", img: "https://images.unsplash.com/photo-1631582053308-40f482e7ace5", author: "Albin Antony",
//     des: "Animation brings graphics or characters to life through motion, enhancing storytelling and visual engagement.",
//     duration: "6 months",price: 7,
//   },
//   {
//     id: 8,title: "Digital Marketing",img: "https://images.unsplash.com/photo-1562577309-4932fdd64cd1",
//     author: "Amal S C",des: "Digital marketing promotes brands online using SEO, social media, content, and ads to reach targeted audiences.",
//     duration: "6 months",price: 8,
//   },

// ]

function App() {
  return (
    <Router>
      <Routes>
        {/* Homepage all sections visible by default */}
        <Route
          path="/"
          element={
            <>
              <Navbar />
              <Carousel />
              {/* <Topcard /> */}
              {/* <About /> */}
              {/* <Category /> */}
              {/* <Courses courseList={courseList}/> */}
              {/* <Courses></Courses> */}
              {/* <Instructor /> */}
              <Footer/>
            </>
          }
        />

        {/* Login page */}
        <Route path="/login" element={<Login />} />

        {/* Register page */}
        <Route path="/register" element={<Register />} />
      </Routes>
    </Router>
  );
}

export default App;
