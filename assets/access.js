/* Owner sign-in (/entrar/). Sends the key to /.netlify/functions/unlock, which sets a private cookie. */
(function(){
  var $ = function(id){ return document.getElementById(id); };
  var st = $("key-status"), btn = $("unlock");
  if(/[?&]locked=1/.test(location.search) && st) st.textContent = "🔒 That page is private for now.";
  if(btn) btn.addEventListener("click", function(){
    var k = ($("key").value || "").trim();
    if(!k){ st.textContent = "Enter your key."; return; }
    st.textContent = "Checking…";
    fetch("/.netlify/functions/unlock", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({key: k})})
      .then(function(r){ return r.ok ? r.json() : r.json().catch(function(){ return {reason: "not-configured"}; }); })
      .then(function(d){
        if(d && d.ok){ st.textContent = "Welcome back!"; location.href = "/biblioteca/"; return; }
        st.textContent = (d && d.reason === "not-configured") ? "Private access isn't set up yet (the key settings in Netlify are missing)." : "That key didn't work.";
      })
      .catch(function(){ st.textContent = "Couldn't check the key. Try again in a moment."; });
  });
})();
