(function(){
  "use strict";
  var PHONE = "+12175521558";
  // Hours in America/Chicago. 0=Sun
  var HOURS = {0:[10,16],1:[9,19],2:[9,19],3:[9,19],4:[9,19],5:[9,19],6:[9,19]};

  function chicagoNow(){
    try{
      var f = new Intl.DateTimeFormat("en-US",{timeZone:"America/Chicago",weekday:"short",hour:"numeric",minute:"numeric",hour12:false});
      var parts = {}; f.formatToParts(new Date()).forEach(function(p){parts[p.type]=p.value;});
      var days = {Sun:0,Mon:1,Tue:2,Wed:3,Thu:4,Fri:5,Sat:6};
      var h = parseInt(parts.hour,10); if(h===24) h=0;
      return {day:days[parts.weekday], mins:h*60+parseInt(parts.minute,10)};
    }catch(e){ var d=new Date(); return {day:d.getDay(), mins:d.getHours()*60+d.getMinutes()}; }
  }
  function fmt(h){ var s=h>=12?"PM":"AM"; var x=h%12||12; return x+" "+s; }
  function status(){
    var n = chicagoNow(), t = HOURS[n.day], open = n.mins>=t[0]*60 && n.mins<t[1]*60, msg;
    if(open){
      var left = t[1]*60-n.mins;
      msg = left<=60 ? "Open now · closes in "+left+" min" : "Open now · until "+fmt(t[1]);
    } else {
      var nd = n.mins < t[0]*60 ? n.day : (n.day+1)%7;
      var lbl = nd===n.day ? "today" : (nd===(n.day+1)%7 ? "tomorrow" : "");
      msg = "Closed · opens "+lbl+" "+fmt(HOURS[nd][0]);
    }
    document.querySelectorAll("[data-status]").forEach(function(el){
      el.classList.toggle("open",open); el.classList.toggle("closed",!open);
      var s = el.querySelector("span"); if(s) s.textContent = msg;
    });
    document.querySelectorAll(".hours tr[data-day]").forEach(function(tr){
      tr.classList.toggle("today", parseInt(tr.getAttribute("data-day"),10)===n.day);
    });
  }
  status(); setInterval(status,60000);

  // mobile menu
  var mob = document.getElementById("mobile");
  document.querySelectorAll("[data-menu]").forEach(function(b){
    b.addEventListener("click",function(){
      var on = !mob.classList.contains("on");
      mob.classList.toggle("on",on); document.body.style.overflow = on?"hidden":"";
      document.querySelector(".burger").setAttribute("aria-expanded",on);
    });
  });

  // reveal on scroll
  if("IntersectionObserver" in window){
    var io = new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target);}});},{rootMargin:"0px 0px -8% 0px"});
    document.querySelectorAll(".rv").forEach(function(el){io.observe(el);});
  } else { document.querySelectorAll(".rv").forEach(function(el){el.classList.add("in");}); }

  // SMS helper: iOS uses &body, Android ?body — "?&body=" works broadly
  function sms(body){ return "sms:"+PHONE+"?&body="+encodeURIComponent(body); }

  // ---- Tire size decoder ----
  var inp = document.getElementById("size");
  if(inp){
    var out = document.getElementById("sidewall"), rows = document.getElementById("decrows"),
        err = document.getElementById("decerr"), txt = document.getElementById("dectext");
    var RE = /^\s*(P|LT|ST|T)?\s*(\d{3})\s*[\/\-\s]?\s*(\d{2})\s*(Z?R|D|B)?\s*[\-\s]?\s*(\d{2}(?:\.\d)?)\s*(\d{2,3}(?:\/\d{2,3})?)?\s*([A-Z])?\s*$/i;
    var TYPES = {P:"Passenger",LT:"Light truck",ST:"Special trailer",T:"Temporary spare"};
    function seg(t,k){ return '<span class="seg" data-k="'+k+'">'+t+'</span>'; }
    function row(k,label,desc,val){ return '<div class="dec-row" data-k="'+k+'"><b>'+label+'</b><span>'+desc+'</span><strong>'+val+'</strong></div>'; }
    function decode(){
      var v = inp.value.toUpperCase().replace(/\s+/g," ").trim(), m = RE.exec(v);
      if(!v){ err.textContent=""; return; }
      if(!m){ err.textContent = "Try a format like 225/65R17 — it's printed on your tire's sidewall."; return; }
      err.textContent = "";
      var type=m[1]||"", w=+m[2], a=+m[3], c=(m[4]||"R"), r=parseFloat(m[5]);
      var sideMM = w*a/100, sideIN = sideMM/25.4, dia = r + 2*sideIN, circ = Math.PI*dia, revs = 63360/circ;
      out.innerHTML = (type?seg(type,"t"):"")+seg(w,"w")+"/"+seg(a,"a")+seg(c,"c")+seg(r,"r")+(m[6]?" "+seg(m[6],"l"):"")+(m[7]?seg(m[7],"s"):"");
      var html = "";
      if(type) html += row("t","Type",TYPES[type]||"Tire type",type);
      html += row("w","Width","Tread width, sidewall to sidewall",w+" mm · "+(w/25.4).toFixed(1)+"\"");
      html += row("a","Aspect","Sidewall height as % of width",a+"% · "+sideIN.toFixed(1)+"\"");
      html += row("c","Build",c.indexOf("R")>-1?"Radial construction":"Bias-ply construction",c);
      html += row("r","Rim","Fits a wheel this diameter",r+"\"");
      html += row("d","Overall","Approx. tire diameter",dia.toFixed(1)+"\"");
      html += row("v","Revs/mi","Approx. revolutions per mile",Math.round(revs));
      rows.innerHTML = html;
      var size = (type||"")+w+"/"+a+c+r;
      txt.href = sms("Hi 4 Big Tires! Do you have "+size+" in stock (new or used)? How much mounted & balanced?");
      document.getElementById("deccall").href = "tel:"+PHONE;
      document.querySelectorAll("#sidewall .seg").forEach(function(s){
        s.addEventListener("mouseenter",function(){ var k=s.dataset.k; document.querySelectorAll('.dec-row').forEach(function(r){r.style.borderColor = r.dataset.k===k?"var(--signal)":"";}); });
      });
    }
    inp.addEventListener("input",decode);
    document.querySelectorAll("[data-ex]").forEach(function(b){ b.addEventListener("click",function(){ inp.value=b.dataset.ex; decode(); }); });
    decode();
  }

  // ---- Quote / message form → text or email (swap for a GHL form embed if desired) ----
  var form = document.getElementById("quote");
  if(form){
    function body(){
      var d = new FormData(form), s = "New request from 4bigtire.com\n";
      s += "Name: "+(d.get("name")||"")+"\nPhone: "+(d.get("phone")||"")+"\nService: "+(d.get("service")||"");
      if(d.get("size")) s += "\nTire size: "+d.get("size");
      if(d.get("vehicle")) s += "\nVehicle: "+d.get("vehicle");
      if(d.get("msg")) s += "\nNotes: "+d.get("msg");
      return s;
    }
    form.addEventListener("submit",function(e){
      e.preventDefault();
      if(!form.reportValidity()) return;
      var via = e.submitter && e.submitter.value;
      if(via==="email"){
        location.href = "mailto:4bigtires.il@gmail.com?subject="+encodeURIComponent("Tire request — "+(new FormData(form).get("name")||""))+"&body="+encodeURIComponent(body());
      } else {
        location.href = sms(body());
      }
    });
  }

  // year
  document.querySelectorAll("[data-year]").forEach(function(el){el.textContent=new Date().getFullYear();});
})();
