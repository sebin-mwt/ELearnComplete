import React from 'react'

function Categorycard({details}) {
  return (
    <>

    <div className="course-card">

            <img src={`http://127.0.0.1:8000${details.imgs}`} alt="Image"/>
            <div className="course-caption">
                  <h5>{details.catgry}</h5>
                  <p>{details.courses}</p>
                <a href="#course">See more..</a>
            </div>
    </div>
        
    </>
  )
}

export default Categorycard