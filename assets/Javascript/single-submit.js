document.querySelectorAll('form[data-once]').forEach(function(form){
    const button = form.querySelector('button[type="submit"]');
    if(!button) return;
    const original = button.textContent

    form.addEventListener('submit', function(e){
        if(e.defaultPrevented) return;
        setTimeout(function(){
            button.disabled = true;
            button.textContent = 'Placing order...';
        }, 0);
    });

    window.addEventListener('pageshow', function(e){
        if(e.persisted){button.disabled = false; button.textContent = original;}
    });
});