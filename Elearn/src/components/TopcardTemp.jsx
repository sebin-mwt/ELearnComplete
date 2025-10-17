import React from 'react'

function TopcardTemp(props) {
  return (
    <>
         <div className="card pop-up" style={{width: "100%"}}>

          <div className="card-body text-center">

          <div className="icon-container mb-3">
          
            <i className={props.data.iconClass} style={{ color: props.data.iconColor }}></i>
    
          </div>

            <h5 className="card-title">{props.data.cname}</h5>

            <p className="card-text">
              {props.data.crdtxt}
            </p>

          </div>
        </div>
    </>
  )
}

export default TopcardTemp