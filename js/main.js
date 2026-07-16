/*
  Theme Name: Nimta - LMS Education HTML Template
  Author: Humayun Ahmed
  Author URL: https://themeforest.net/user/pixelcurve
  Support: humayunahmed82@gmail.com
  Description: Creative  HTML5 template.
  Version: 1.0
*/


$(function() {
    
    "use strict";
    
    //===== Prealoder
    
    $(window).on('load', function(event) {
        $('.preloader').delay(500).fadeOut(500);
    });
    
    
    //===== Search
    
    $('#search').on('click', function(){
        $(".search-box").fadeIn(600);
    });
    $('.closebtn').on('click', function(){
        $(".search-box").fadeOut(600);
    });
    
    
    //===== Sticky
    
    $(window).on('scroll', function(event) {    
        var scroll = $(window).scrollTop();
        if (scroll < 245) {
            $(".navigation").removeClass("sticky");
            $(".navigation-3 img").attr("src", "images/logo-2.png");
        } else{
            $(".navigation").addClass("sticky");
            $(".navigation-3 img").attr("src", "images/logo.png");
        }
    });
    
    
    //===== Mobile Menu
    
    $(".navbar-toggler").on('click', function() {
        $(this).toggleClass("active");
    });
    
    var subMenu = $('.sub-menu-bar .navbar-nav .sub-menu');
    
    if(subMenu.length) {
        subMenu.parent('li').children('a').append(function () {
            return '<button class="sub-nav-toggler"> <i class="fa fa-chevron-down"></i> </button>';
        });
        
        var subMenuToggler = $('.sub-menu-bar .navbar-nav .sub-nav-toggler');
        
        subMenuToggler.on('click', function() {
            $(this).parent().parent().children('.sub-menu').slideToggle();
            return false
        });
        
    }
    
    
    
    //===== Slick Slider
    
        function mainSlider() {
            
        var BasicSlider = $('.slider-active');
            
        BasicSlider.on('init', function(e, slick) {
            var $firstAnimatingElements = $('.single-slider:first-child').find('[data-animation]');
            doAnimations($firstAnimatingElements);
        });
            
        BasicSlider.on('beforeChange', function(e, slick, currentSlide, nextSlide) {
            var $animatingElements = $('.single-slider[data-slick-index="' + nextSlide + '"]').find('[data-animation]');
            doAnimations($animatingElements);
        });
            
        BasicSlider.slick({
            autoplay: true,
            autoplaySpeed: 10000,
            pauseOnHover: false,
            dots: false,
            fade: true,
			arrows: true,
            prevArrow:'<span class="prev"><i class="fa fa-angle-left"></i></span>',
            nextArrow: '<span class="next"><i class="fa fa-angle-right"></i></span>',
            responsive: [
                { breakpoint: 767, settings: { dots: false, arrows: false } }
            ]
        });

        function doAnimations(elements) {
            var animationEndEvents = 'webkitAnimationEnd mozAnimationEnd MSAnimationEnd oanimationend animationend';
            elements.each(function() {
                var $this = $(this);
                var $animationDelay = $this.data('delay');
                var $animationType = 'animated ' + $this.data('animation');
                $this.css({
                    'animation-delay': $animationDelay,
                    '-webkit-animation-delay': $animationDelay
                });
                $this.addClass($animationType).one(animationEndEvents, function() {
                    $this.removeClass($animationType);
                });
            });
        }
    }
    mainSlider();
    
    
    //===== Slick Category Slied
    
    $('.category-slied').slick({
        dots: false,
        infinite: false,
        speed: 800,
        slidesToShow: 3,
        slidesToScroll: 1,
        arrows: true,
        prevArrow:'<span class="prev"><i class="fa fa-angle-left"></i></span>',
        nextArrow: '<span class="next"><i class="fa fa-angle-right"></i></span>',
        responsive: [
        {
          breakpoint: 922,
          settings: {
            slidesToShow: 3,
            slidesToScroll: 1,
          }
        },
        {
          breakpoint: 768,
          settings: {
            slidesToShow: 2,
            slidesToScroll: 1
          }
        },
        {
          breakpoint: 576,
          settings: {
            slidesToShow: 1,
            slidesToScroll: 1
          }
        }
        // You can unslick at a given breakpoint now by adding:
        // settings: "unslick"
        // instead of a settings object
        ]
    });
    
    
    //===== Slick Course Slied
    
    $('.course-slied').slick({
        dots: false,
        infinite: true,
        speed: 800,
        slidesToShow: 3,
        slidesToScroll: 1,
        autoplay: true,
        autoplaySpeed: 5000,
        arrows: true,
        prevArrow:'<span class="prev"><i class="fa fa-angle-left"></i></span>',
        nextArrow: '<span class="next"><i class="fa fa-angle-right"></i></span>',
        responsive: [
        {
          breakpoint: 1200,
          settings: {
            slidesToShow: 3,
            slidesToScroll: 1,
          }
        },
        {
          breakpoint: 992,
          settings: {
            slidesToShow: 2,
            slidesToScroll: 1,
          }
        },
        {
          breakpoint: 768,
          settings: {
            slidesToShow: 1,
            slidesToScroll: 1,
            arrows: false,
          }
        },
        // You can unslick at a given breakpoint now by adding:
        // settings: "unslick"
        // instead of a settings object
        ]
    });
    
    
    //====== Magnific Popup
    
    $('.Video-popup').magnificPopup({
        type: 'iframe'
        // other options
    });
    
    
    //===== Slick testimonial Slied
    
    $('.testimonial-slied').slick({
        dots: true,
        infinite: true,
        speed: 800,
        autoplay: true,
        autoplaySpeed: 5000,
        slidesToShow: 2,
        slidesToScroll: 1,
        arrows: false,
        responsive: [
        {
          breakpoint: 1200,
          settings: {
            slidesToShow: 2,
            slidesToScroll: 1,
          }
        },
        {
          breakpoint: 992,
          settings: {
            slidesToShow: 1,
            slidesToScroll: 1
          }
        },
        {
          breakpoint: 768,
          settings: {
            slidesToShow: 1,
            slidesToScroll: 1
          }
        },
        {
          breakpoint: 576,
          settings: {
            slidesToShow: 1,
            slidesToScroll: 1
          }
        }
        // You can unslick at a given breakpoint now by adding:
        // settings: "unslick"
        // instead of a settings object
        ]
    });
    
    
    //===== Slick testimonial Slied
    
    $('.patnar-slied').slick({
        dots: false,
        infinite: true,
        autoplay: true,
        autoplaySpeed: 5000,
        speed: 800,
        slidesToShow: 4,
        slidesToScroll: 1,
        arrows: false,
        responsive: [
        {
          breakpoint: 1200,
          settings: {
            slidesToShow: 4,
            slidesToScroll: 1,
          }
        },
        {
          breakpoint: 992,
          settings: {
            slidesToShow: 3,
            slidesToScroll: 1
          }
        },
        {
          breakpoint: 768,
          settings: {
            slidesToShow: 2,
            slidesToScroll: 1
          }
        },
        {
          breakpoint: 576,
          settings: {
            slidesToShow: 2,
            slidesToScroll: 1
          }
        }
        // You can unslick at a given breakpoint now by adding:
        // settings: "unslick"
        // instead of a settings object
        ]
    });
    
    
    //===== Back to top
    
    // Show or hide the sticky footer button
    $(window).on('scroll', function(event) {
        if($(this).scrollTop() > 600){
            $('.back-to-top').fadeIn(200)
        } else{
            $('.back-to-top').fadeOut(200)
        }
    });
    
    
    //Animate the scroll to yop
    $('.back-to-top').on('click', function(event) {
        event.preventDefault();
        
        $('html, body').animate({
            scrollTop: 0,
        }, 1500);
    });
    
    
    //===== Counter Up
    
    $('.counter').counterUp({
        delay: 10,
        time: 3000
    });
    
    
    //===== Slick testimonial Slied
    
    $('.student-slied').slick({
        dots: false,
        infinite: true,
        autoplay: true,
        autoplaySpeed: 5000,
        speed: 800,
        slidesToShow: 1,
        slidesToScroll: 1,
        arrows: false,
    });
    
    
    
    //===== Nice Select
    
    $('select').niceSelect();
    
    
    
    //===== Count Down
    
    $('[data-countdown]').each(function() {
      var $this = $(this), finalDate = $(this).data('countdown');
      $this.countdown(finalDate, function(event) {
        $this.html(event.strftime('<div class="count-down-time"><div class="singel-count"><span class="number">%D :</span><span class="title">Days</span></div><div class="singel-count"><span class="number">%H :</span><span class="title">Hours</span></div><div class="singel-count"><span class="number">%M :</span><span class="title">Minuits</span></div><div class="singel-count"><span class="number">%S</span><span class="title">Seconds</span></div></div>'));
      });
    });
    
    
    //=====  Rating selection
    
    $('.reviews-form').on('click', '.rate-wrapper .rate .rate-item', function() {
        var self = $(this),
            target = self.parent('.rate');
        target.addClass('selected');
        target.find('.rate-item').removeClass('active');
        self.addClass('active');
    });
        
    
    
    //===== Nice Number
    
    $('input[type="number"]').niceNumber({
        // custom button text
        buttonDecrement: "<i class='fa fa-sort-asc' ></i>",
        buttonIncrement: "<i class='fa fa-sort-desc' ></i>",

    });

    
    
    //===== Magnific Popup
    
    $('.shop-items').magnificPopup({
      type: 'image',
      gallery:{
        enabled:true
      }
    });

    //===== Event video player controls
    function initEventVideoControls() {
        var videoContainer = document.querySelector('.singel-event-list .event-video-wrapper');
        var videoFrame = document.getElementById('nimtaVideoPlayer');
        if (!videoContainer || !videoFrame) return;

        var tag = document.createElement('script');
        tag.src = 'https://www.youtube.com/iframe_api';
        var firstScriptTag = document.getElementsByTagName('script')[0];
        firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);

        window.onYouTubeIframeAPIReady = function() {
            window.nimtaYTPlayer = new YT.Player('nimtaVideoPlayer');
        };

        videoContainer.addEventListener('click', function(event) {
            var button = event.target.closest('[data-action]');
            if (!button) return;
            var action = button.getAttribute('data-action');
            if (action === 'fullscreen') {
                if (videoFrame.requestFullscreen) {
                    videoFrame.requestFullscreen();
                } else if (videoFrame.webkitRequestFullscreen) {
                    videoFrame.webkitRequestFullscreen();
                } else if (videoFrame.mozRequestFullScreen) {
                    videoFrame.mozRequestFullScreen();
                } else if (videoFrame.msRequestFullscreen) {
                    videoFrame.msRequestFullscreen();
                }
                return;
            }
            if (window.nimtaYTPlayer && typeof window.nimtaYTPlayer[action] === 'function') {
                window.nimtaYTPlayer[action]();
            }
        });
    }

    initEventVideoControls();

    //===== NIMTA Enrollment Modal
    function initNimtaEnrollmentModal() {
        var modalMarkup = `
<div id="enrollModal" class="modal-overlay">
  <div class="modal-content">
    <span class="close-modal" id="closeModalBtn">&times;</span>
    <div id="formState">
      <div class="modal-header-box">
        <h3>NIMTA Student Enrollment</h3>
        <p>Apply for the upcoming Youth Empowerment Batch</p>
      </div>
      <form id="nimtaEnrollForm">
        <div class="form-group">
          <label for="studentName">Full Name</label>
          <input type="text" id="studentName" required placeholder="Enter your full name">
        </div>
        <div class="form-group">
          <label for="studentPhone">Phone Number</label>
          <input type="tel" id="studentPhone" required placeholder="e.g., 08012345678">
        </div>
        <div class="form-group">
          <label for="barrackName">Barrack / Command Location</label>
          <input type="text" id="barrackName" required placeholder="e.g., Mogadishu Cantonment, Mambilla Barracks">
        </div>
        <div class="form-group">
          <label for="courseSelect">Select Preferred Program</label>
          <select id="courseSelect" required>
            <option value="" disabled selected>-- Choose a Course --</option>
            <option value="connected">Get Connected (Digital Awareness) - 6 Weeks</option>
            <option value="it-essentials">IT Essentials - 6 Weeks</option>
            <option value="web-design">Web Design - 6 Weeks</option>
            <option value="python">Python Programming - 6 Weeks</option>
            <option value="cyber">Cybersecurity Fundamentals - 6 Weeks</option>
            <option value="fashion">Fashion Design &amp; Creative Arts - 3 Months</option>
          </select>
        </div>
        <button type="submit" class="form-submit-btn">Submit Application</button>
      </form>
    </div>
    <div id="successState" style="display: none;">
      <div class="success-icon">🎖️</div>
      <h2>Application Submitted Successfully!</h2>
      <p>Thank you for applying to the NAOWA Institute of Technology and Management (NIMTA).</p>
      <div class="success-notice">
        <strong>Please Note:</strong> Your application has been received. You will be formally notified via phone call or SMS if you are accepted into our next coming batch.
      </div>
      <button id="successCloseBtn" class="form-submit-btn" style="background-color: var(--nimta-black);">Close Window</button>
    </div>
  </div>
</div>
`;

        $('body').append(modalMarkup);

        var modal = document.getElementById('enrollModal');
        var enrollForm = document.getElementById('nimtaEnrollForm');
        var formState = document.getElementById('formState');
        var successState = document.getElementById('successState');
        var closeModalBtn = document.getElementById('closeModalBtn');
        var successCloseBtn = document.getElementById('successCloseBtn');

        var enrollmentButtons = Array.from(document.querySelectorAll('a.main-btn, button.main-btn, a.btn-enroll, button.btn-enroll, a.enroll-btn, button.enroll-btn, [href="#enroll"]'))
            .filter(function(element) {
                var text = element.textContent.trim().toLowerCase();
                return /apply now|enroll now|start trial|start learning|get started|book your seat/.test(text);
            });

        enrollmentButtons.forEach(function(button) {
            button.addEventListener('click', function(event) {
                if (button.tagName.toLowerCase() === 'a') {
                    event.preventDefault();
                }

                formState.style.display = 'block';
                successState.style.display = 'none';
                enrollForm.reset();
                modal.style.display = 'flex';
            });
        });

        if (enrollForm) {
            enrollForm.addEventListener('submit', function(event) {
                event.preventDefault();

                var applicantData = {
                    name: document.getElementById('studentName').value,
                    phone: document.getElementById('studentPhone').value,
                    barrack: document.getElementById('barrackName').value,
                    course: document.getElementById('courseSelect').value
                };

                console.log('New NIMTA Applicant:', applicantData);

                formState.style.display = 'none';
                successState.style.display = 'block';
            });
        }

        var hideModal = function() { modal.style.display = 'none'; };
        closeModalBtn.addEventListener('click', hideModal);
        successCloseBtn.addEventListener('click', hideModal);

        window.addEventListener('click', function(event) {
            if (event.target === modal) {
                hideModal();
            }
        });
    }

    initNimtaEnrollmentModal();
    
    
    
    
    
    
    
    
    
    
    
    
    
});
