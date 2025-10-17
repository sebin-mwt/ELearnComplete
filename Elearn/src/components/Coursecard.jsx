import React from 'react'
import { Link } from 'react-router-dom';

function Coursecard({data}) {

  // checking whether the path or url is coming
  const imageUrl = data.img.startsWith("http")? data.img:`http://127.0.0.1:8000${data.img}`;

  return (
    <>
            
            <div className="col-lg-3 col-md-6 col-sm-10 col-10 mt-md-2 mt-sm-2">
             
            <div className="card pop-up">
                <img src={imageUrl} className="card-img-top" alt="no image"/>
                <div className="card-body">
            
                <h5 className="card-title">{data.title}</h5>
                <p className="text-muted mb-2"><i className="fa-solid fa-user" style={{color: "#4ccfe1"}}></i>{data.author}</p>
                
                <p className="card-text">{data.des}</p>
                <p>Duration: {data.duration}</p>
                <p>Price: ${data.price}</p>
            
                <div className="text-center">
                    <Link to="/register" className="btn btn-outline-dark">Enroll Now</Link>
                </div>
                </div>
            </div>
        
            </div>

    
    </>
  )
}

export default Coursecard