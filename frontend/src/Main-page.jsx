import {  useEffect, useState } from "react";
import { supabase } from "./lib/supabaseClient";

import "./App.css";

function Mainpage() {

  const [profile, setProfile] = useState();

  async function SignOut (){
    const { error } = await supabase.auth.signOut()
    console.log(error)
  }
  
  async function loadToken (){
    const { data, error } = await supabase.auth.getSession()
    return data.session.access_token
  }
  
  async function loadSession() {
    try{
    const token = await loadToken()
   const response = await fetch(import.meta.env.VITE_API_URL + "/me", {
    method: "GET",
    headers : {
      Authorization: `Bearer ${token}`,
    }
   })
   if (!response.ok) {
    throw new Error(`Response Status: ${response.status}`)
   }
   const data = await response.json()
   setProfile(data)
  } catch (error){
    console.error('Request failed', error)
  }

  }

  useEffect(()=> {
    loadSession()
  },[])
  

  /*fetch("http://localhost:8000/health").then(r => r.json()).then(console.log)
  */

  return (
    <>
      <div>
        <h1>Congrats ! Welcome to Pepper</h1> <br />
        <div>
          {profile ? JSON.stringify(profile) : "Loading" }
        </div>
        <button onClick={SignOut}>Sign Out</button>
      </div>
    </>
  );
}

export default Mainpage;
