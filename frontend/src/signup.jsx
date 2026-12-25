import { useState } from "react";
import { supabase } from "./lib/supabaseClient";

import "./App.css";

function Sign_up() {
  const [errorMsg, setErrorMsg] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  async function Signup(event) {
    event.preventDefault();
    const { error } = await supabase.auth.signUp({
      email,
      password,
    });
      
    if (error !== null){
      setErrorMsg(error.message);
    }
  }


  return (
    <>
      <div>
        <form onSubmit={Signup} onClick={(e) => setErrorMsg(null)} >
          <h1>Sign up page</h1>
          <label>
            Email :
            <input name="email" type="email" required value={email} onChange={(e) => setEmail(e.target.value)}/>
          </label>
          <label>
            <br />
            Password :
            <input name="password" type="password" required value={password} onChange={(e) => setPassword(e.target.value)}/>
          </label>{" "}
          <br />
          <button type="submit">Sign up</button>
          <p>
            {errorMsg}
          </p>
        </form>
      </div>
    </>
  );
}

export default Sign_up;
