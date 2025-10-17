import React from 'react'

function Instructorcard(props) {
  return (
    <div>
      <div className="card instructor-card">

        <img src={props.data.imgs} className="card-img-top" alt="user image"/>
        
        <div className="card-body">

          <h5 className="card-title">{props.data.inst_name}</h5>
          <p className="card-text">{props.data.role}</p>

        </div>

        <div className="p-2">

          <span><a href={props.data.fbook} className="card-link" title="facebook"><i className="fa-brands fa-facebook"></i></a></span>
          <span><a href={props.data.insta} title="instagram" className="card-link"><i className="fa-brands fa-instagram"></i></a></span>
          <span><a href={props.data.mail} title="mail" className="card-link"><i className="fa-solid fa-envelope"></i></a></span>
        </div>

      </div>
    </div>
  )
}

export default Instructorcard