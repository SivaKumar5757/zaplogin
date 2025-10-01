document.addEventListener("DOMContentLoaded", function () {
    let searchInput = document.getElementById("searchInput");
    let debounceTimeout;
    let clearall = document.querySelector(".clearall");
    let resultsContainer = document.getElementById("resultsContainer");
    let searchResultsContainer = document.getElementById("searchresultscontainer");
    let suggestionContainer=document.getElementById("suggestioncontent");
    let contentContainer = document.getElementById("contentcontainer");
    let queryText = document.getElementById("queryText");
    let ham = document.querySelector(".menubar");
    let head = document.querySelector(".navbar");
    let brand = document.querySelector(".brand");
    let search = document.querySelector("#searchForm");
    let searchicon = document.querySelector(".searchicon");
  
    function updateUI(query) {
    
        if (query.trim() !== "") {
            searchResultsContainer.style.display = "block";
            suggestionContainer.style.display="none";
            contentContainer.style.display = "none";
            queryText.innerText = `${query}`;
        } else {
          if (window.innerWidth > 600){
            searchResultsContainer.style.display = "none";
            // document.getElementById("suggestioncontent").style.display="none";
            contentContainer.style.display = "block";
            queryText.innerText = "";
          }
          else{
            searchResultsContainer.style.display = "none";
            document.getElementById("suggestioncontent").style.display="block";
          }
        }
        
    }
  
    function getQueryFromURL() {
        let match = window.location.pathname.match(/\/search\/(.*)\//);
        return match ? decodeURIComponent(match[1]) : "";
    }
  
    function updateSearch(query, immediate = false) {
        let newUrl = query ? `/search/${encodeURIComponent(query)}/` : "/home/";
        history.replaceState(null, "", newUrl);
  
        clearTimeout(debounceTimeout);
        if (immediate) {
            fetchResults(newUrl, query);
        } else {
            debounceTimeout = setTimeout(() => {
                fetchResults(newUrl, query);
            }, 150);
        }
    }
  
    function fetchResults(url, query) {
        fetch(url, { headers: { "X-Requested-With": "XMLHttpRequest" } })
            .then(response => response.text())
            .then(html => {
                let parser = new DOMParser();
                let doc = parser.parseFromString(html, "text/html");
  
                let newResults = doc.getElementById("resultsContainer");
                if (newResults) {
                    resultsContainer.innerHTML = newResults.innerHTML;
                    updateUI(query);
                }
            });
    }
  
    function toggleClearButton() {
        if (clearall) {
            clearall.style.display = searchInput.value.length > 0 ? "block" : "none";
        }
    }
  
    searchInput.addEventListener("input", function () {
        let query = searchInput.value.trim();
        toggleClearButton();
        updateSearch(query);
    });
  
    if (clearall) {
        clearall.addEventListener("click", function (event) {
          event.preventDefault();
          searchInput.value = "";
          toggleClearButton();
          searchInput.focus();
        });
  
        toggleClearButton();
    }
  
    searchInput.addEventListener("keypress", function (event) {
        if (event.key === "Enter") {
            event.preventDefault();
            let query = searchInput.value.trim();
  
            if (query === "") {
                updateSearch("", true);
                updateUI("");
                if (window.innerWidth <= 600) {
                  if (seachimg.getAttribute("src") === "/static/images/search.png") {
                    seachimg.setAttribute("src", "/static/images/backarrow.png");
                    seachimg.setAttribute("alt", "Back");
                  } else {
                    seachimg.setAttribute("src", "/static/images/search.png");
                    seachimg.setAttribute("alt", "searchicon");
                  }
                  searchicon.classList.toggle("movesearchicon");
                  ham.classList.toggle("hide");
                  brand.classList.toggle("hide");
                  search.classList.toggle("display");
                  head.classList.toggle("movenav");
                }
            } else {
                updateSearch(query, true);
            }
        }
    }
  
  );
  
    window.addEventListener("popstate", function () {
        fetchResults(window.location.pathname, getQueryFromURL());
    });
  
    let initialQuery = getQueryFromURL();
    if (initialQuery) {
        searchInput.value = initialQuery;
        fetchResults(window.location.pathname, initialQuery);
    } else {
        updateUI("");
    }
  
  
  
  
    document.getElementById("preloader").style.display = "none";            
    document.body.style.visibility = "visible";
    document.body.style.opacity = "1";
  });
  function isSearchPath() {
    return window.location.pathname.startsWith("/search/");
  
  }
  function getDeviceType() {
    const ua = navigator.userAgent;
    if (/mobile/i.test(ua)) return "Mobile";
    if (/tablet/i.test(ua)) return "Mobile";
    return "Desktop";
  }
  
  
  
  
  var ham = document.querySelector(".menubar");
  var head = document.querySelector(".navbar");
  var nav = document.querySelector(".nav-links");
  var brand = document.querySelector(".brand");
  var img = ham.querySelector("img");
  var search = document.querySelector("#searchForm");
  const body = document.body;
  var searchicon = document.querySelector(".searchicon");
  var seachimg = searchicon.querySelector("img");
  var usermenu = document.querySelector(".usermenu");
  var searchInput = document.getElementById("searchInput");
  let clearall = document.querySelector(".clearall");
  const navLinks = document.querySelectorAll(".navlinknow");
  let suggestionContainer=document.getElementById("suggestioncontent");
  
  
  navLinks.forEach((link) => {
    if (window.location.href.includes(link.href)) {
      link.parentElement.classList.add("linkactive");
    }
  });
  ham.addEventListener("click", () => {
    head.classList.toggle("active");
    search.classList.toggle("hide");
    searchicon.classList.toggle("hide");
    nav.classList.toggle("navmenu");
    body.classList.toggle("no-scroll");
    if (getDeviceType()=="Mobile"){
      ham.classList.toggle("correction-littlespace2");
    }
    else{
      ham.classList.toggle("correction-littlespace3");
    }
    brand.classList.toggle("correction-littlespace");
    document.querySelectorAll(".usermenu").forEach(menu => {
      menu.classList.toggle("visible");
  });
  if (window.innerWidth > 950){
      document.querySelectorAll(".usermenu1").forEach(menu => {
          menu.classList.toggle("hide");
      });
  }
   
  });
  window.addEventListener("resize", () => {
    if (head.classList.contains("active")) {
      head.classList.toggle("active");
      search.classList.toggle("hide");
      searchicon.classList.toggle("hide");
      nav.classList.toggle("navmenu");
      body.classList.toggle("no-scroll");
      if (getDeviceType()=="Mobile"){
        ham.classList.toggle("correction-littlespace2");
      }
      else{
        ham.classList.toggle("correction-littlespace3");
      }    brand.classList.toggle("correction-littlespace");
      document.querySelectorAll(".usermenu").forEach(menu => {
        menu.classList.toggle("visible");
      });
      if (window.innerWidth > 950){
          document.querySelectorAll(".usermenu1").forEach(menu => {
              menu.classList.toggle("hide");
          });
      }
      
    }
    if (window.innerWidth > 600 && search.classList.contains("display")) {
      if (seachimg.getAttribute("src") === "/static/images/search.png") {
        seachimg.setAttribute("src", "/static/images/backarrow.png");
        seachimg.setAttribute("alt", "Back");
      } else {
        seachimg.setAttribute("src", "/static/images/search.png");
        seachimg.setAttribute("alt", "searchicon");
      }
      searchicon.classList.toggle("movesearchicon");
      if (searchInput.value.length==0){
        document.getElementById("suggestioncontent").style.display="none";
      }
      document.getElementById("contentcontainer").style.display="block";
      ham.classList.toggle("hide");
      brand.classList.toggle("hide");
      search.classList.toggle("display");
      head.classList.toggle("movenav");
    }
    if (isSearchPath()){
      clearall.style.display = "block";
      if (window.innerWidth < 600) {
        if (!search.classList.contains("display")){
          if (seachimg.getAttribute("src") === "/static/images/search.png") {
            seachimg.setAttribute("src", "/static/images/backarrow.png");
            seachimg.setAttribute("alt", "Back");
          } else {
            seachimg.setAttribute("src", "/static/images/search.png");
            seachimg.setAttribute("alt", "searchicon");
          }
          searchicon.style.display = "block";
          searchicon.classList.toggle("movesearchicon");
          if (searchInput.value.length==0){
            document.getElementById("suggestioncontent").style.display="block";
          }
          ham.classList.toggle("hide");
          brand.classList.toggle("hide");
          search.classList.toggle("display");
          clearall.style.display = "block";
          head.classList.toggle("movenav");
          searchInput.focus();
        }
        }
        else{
          search.style.display = "flex";
          searchicon.style.display = "none";
      }
    }
    else{
      if (window.innerWidth <= 600 ) {
        search.style.display = "none";
        searchicon.style.display = "block";
    } 
    else{
      search.style.display = "flex";
        searchicon.style.display = "none";
    }
    }
    }
  
  );
  
  searchicon.addEventListener("click", () => {
    if (seachimg.getAttribute("src") === "/static/images/search.png") {
      seachimg.setAttribute("src", "/static/images/backarrow.png");
      seachimg.setAttribute("alt", "Back");
      searchicon.classList.toggle("movesearchicon");
      if (window.innerWidth <=600){
        document.getElementById("contentcontainer").style.display="none";
        document.getElementById("suggestioncontent").style.display="block";
      }
      ham.classList.toggle("hide");
      brand.classList.toggle("hide");
      search.classList.toggle("display");
      head.classList.toggle("movenav");
      searchInput.focus();
    } else {
      document.getElementById("suggestioncontent").style.display="none";
      history.replaceState(null,"","/home/");
      window.location.href = "/home/";
      // seachimg.setAttribute("src", "/static/images/search.png");
      // seachimg.setAttribute("alt", "searchicon");
      // searchicon.classList.toggle("movesearchicon");
      // ham.classList.toggle("hide");
      // search.style.display = "none";
      // brand.classList.toggle("hide");
      // search.classList.toggle("display");
      // head.classList.toggle("movenav");
    }
  });
  
  
  
  const header = document.querySelector(".navbar");
  let prevScrollPos = window.pageYOffset;
  
  window.onscroll = function () {
    let currentScrollPos = window.pageYOffset;
    if (prevScrollPos < currentScrollPos && currentScrollPos > 80) {
      header.offsetHeight;
      header.classList.add("hidden");
    } else {
      header.offsetHeight;
      header.classList.remove("hidden");
    }
    prevScrollPos = currentScrollPos;
  };
  // const year = new Date().getFullYear();
  // document.querySelector(
  //   ".footer-bottom p"
  // ).innerHTML = `© ${year} Sri Velavan. All rights reserved.`;
  
  function toggleClearButton() {
    if (clearall) {
        clearall.style.display = searchInput.value.length > 0 ? "block" : "none";
    }
  }
  
  window.addEventListener("load", function () {
    if (isSearchPath()){
      clearall.style.display = "block";
      if (window.innerWidth < 600) {
        if (!search.classList.contains("display")){
          if (seachimg.getAttribute("src") === "/static/images/search.png") {
            seachimg.setAttribute("src", "/static/images/backarrow.png");
            seachimg.setAttribute("alt", "Back");
          } else {
            seachimg.setAttribute("src", "/static/images/search.png");
            seachimg.setAttribute("alt", "searchicon");
          }
          document.getElementById("suggestioncontent").style.display="block";
          searchicon.style.display = "block";
          searchicon.classList.toggle("movesearchicon");
          ham.classList.toggle("hide");
          brand.classList.toggle("hide");
          search.classList.toggle("display");
          clearall.style.display = "block";
          head.classList.toggle("movenav");
          searchInput.focus();
        }
        else{
          search.style.display = "none";
          searchicon.style.display = "block";
      }
        }
      //   else{
      //     search.style.display = "flex";
      //     searchicon.style.display = "none";
      // }
    }
    else{
    if (window.innerWidth <= 600 ) {
        search.style.display = "none";
        searchicon.style.display = "block";
        if (window.location.pathname === "/explore/") {
  
          document.getElementById("suggestioncontent").style.display="block";
        }
        else{
          document.getElementById("suggestioncontent").style.display="none";
        }
    } 
    else{
      search.style.display = "flex";
      searchicon.style.display = "none";
      if (window.location.pathname === "/explore/") {
        document.getElementById("suggestioncontent").style.display="block";
      }
      else{
        document.getElementById("suggestioncontent").style.display="none";
      }  }
    }
  });