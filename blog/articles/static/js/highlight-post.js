$(document).ready(function(){

    var $logo = $('#site-logo');
    var originalWidth = $logo.width();

    $logo.hover(
        function(){
            $(this).stop().animate({
                width: originalWidth + 20
            }, 300);
        },
        function(){
            $(this).stop().animate({
                width: originalWidth
            }, 300);
        }
    );

});