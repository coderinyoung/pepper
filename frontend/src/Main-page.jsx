import {  useState } from "react";
import { supabase } from "./lib/supabaseClient";

import "./App.css";

function Mainpage() {

  async function SignOut (){
    const { error } = await supabase.auth.signOut()
    console.log(error)
  }


  return (
    <>
      <div>
        <h1>Congrats ! Welcome to Pepper</h1> <br />
        <button onClick={SignOut}>Sign Out</button>
      </div>
    </>
  );
}

export default Mainpage;
