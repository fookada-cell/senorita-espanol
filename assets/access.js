/* Membership: subscribe button + access key.
   CHECKOUT_URL is the payment page (set once the payment account exists).
   Unlocking checks the key with /.netlify/functions/unlock (added together with the payment setup). */
(function(){
  var CHECKOUT_URL = "";
  var $ = function(id){ return document.getElementById(id); };
  var sub = $("subscribe"), st = $("key-status");
  if(/[?&]locked=1/.test(location.search) && st){ st.textContent = "🔒 That page is for members. Subscribe, or unlock it with your access key."; var k0 = $("key"); if(k0) k0.focus(); }
  if(sub){
    if(CHECKOUT_URL){ sub.href = CHECKOUT_URL; }
    else sub.addEventListener("click", function(e){ e.preventDefault(); if(st) st.textContent = "Subscriptions open very soon. In the meantime, enjoy the free episode!"; });
  }
  var btn = $("unlock");
  if(btn) btn.addEventListener("click", function(){
    var k = ($("key").value || "").trim();
    if(!k){ st.textContent = "Paste the access key from your receipt email."; return; }
    st.textContent = "Checking…";
    fetch("/.netlify/functions/unlock", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({key: k})})
      .then(function(r){ return r.ok ? r.json() : Promise.reject(r.status); })
      .then(function(d){
        if(d && d.ok){ st.textContent = "Unlocked. Welcome!"; location.href = "/biblioteca/"; return; }
        var why = {expired: "This subscription has ended. Renew it to continue.", inactive: "This subscription isn't active.", disabled: "This key has been disabled.", "not-configured": "Member access opens together with subscriptions, very soon."}[d && d.reason];
        st.textContent = why || "That key didn't work. Check it in your receipt email, or contact us.";
      })
      .catch(function(){ st.textContent = "Member access opens together with subscriptions, very soon."; });
  });
})();
