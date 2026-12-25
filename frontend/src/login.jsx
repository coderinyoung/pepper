import {  useState } from "react";
import { supabase } from "./lib/supabaseClient";

import "./App.css";

function Login() {
  const [errorMsg, setErrorMsg] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  async function Signin(event) {
    event.preventDefault();
    const { data, error } = await supabase.auth.signInWithPassword({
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
        <form onSubmit={Signin} onClick={(e) => setErrorMsg(null)}>
          <h1>login page</h1>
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
          <button type="submit">Login</button>
          <p>

            {errorMsg}
          </p>
        </form>
      </div>
    </>
  );
}

export default Login;
