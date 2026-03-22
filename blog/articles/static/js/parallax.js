$(document).ready(function(){
    var $parallaxElements = $('.icons-for-parallax img');

    $(window).on("scroll", function () {
    let scroll = $(this).scrollTop();

    $(".l1").css("transform", "translateY(" + scroll * 0.15 + "px)");
    $(".l2").css("transform", "translateY(" + scroll * 0.10 + "px)");
    $(".l3").css("transform", "translateY(" + scroll * 0.05 + "px)");
});
});
