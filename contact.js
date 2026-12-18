(function () {
  var f = document.getElementById("cf"), err = document.getElementById("cf-err");
  var to = ["kssp.apps", "gmail.com"].join("@");
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    if (document.getElementById("cf-hp").value) return;
    var name = document.getElementById("cf-name").value.trim();
    var email = document.getElementById("cf-email").value.trim();
    var topic = document.getElementById("cf-topic").value;
    var msg = document.getElementById("cf-msg").value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { err.textContent = "Please enter a valid email address so the developer can reply."; return; }
    if (!msg) { err.textContent = "Please write a message."; return; }
    err.textContent = "";
    var body = msg + "\n\n--\nFrom: " + (name || "(no name)") + " <" + email + ">\nTopic: " + topic + "\nApp: Remote Viewfinder";
    location.href = "mailto:" + to + "?subject=" + encodeURIComponent("Remote Viewfinder: " + topic) + "&body=" + encodeURIComponent(body);
  });
})();
