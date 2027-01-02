import { useEffect, useState } from "react";
import { supabase } from "./lib/supabaseClient";
import Login from "./login.jsx";
import Signup from "./signup.jsx";
import Mainpage from "./Main-page.jsx";

import "./App.css";

function Form() {
  const [formOpt, setFormOpt] = useState(false);
  const [sessionState, setSessionState] = useState(false);

  useEffect(() => {
    const {data} = supabase.auth.onAuthStateChange((event, session) => {
      if (session) {
        setSessionState(true) 
      }
      else 
        {setSessionState(false) 
        }
    });

    return () => {
      data.subscription.unsubscribe()
    }
  }, []);

    function Option (){
    return(
      <div>
       <button type="button" aria-pressed={!formOpt} onClick={(e) => setFormOpt(false)} >
        Sign up
      </button>
      <button type="button" aria-pressed={formOpt}  onClick={(e) => setFormOpt(true)}>
        Login
      </button>{" "}
      <br />
      </div>
    );
  }


  function FormOpt (formOpt){
    if (formOpt){
      return(
        <>
        <Option />
        <Login />
        </>
      )
    }
    return(
      <>
      <Option />
      <Signup />
      </>
    )
  }


  return (
    <div>
      {sessionState ? <Mainpage /> : ( FormOpt(formOpt))}
    </div>
  );
}

export default Form;
