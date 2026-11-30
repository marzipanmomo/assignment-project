(function () {
    let counter = 0;

    document.querySelectorAll('input[data-suggest-url]').forEach(function (input) {
        const wrap = input.parentElement;
        const list = wrap.querySelector('.suggest-list');
        const clear = wrap.querySelector('.search-clear');
        const form = input.form;
        const url = input.dataset.suggestUrl;
        const showAll = input.hasAttribute('data-suggest-all');
        const hadQuery = input.defaultValue.trim() !== '';   // the page was loaded with a search
        let timer = null;
        let controller = null;
        let activeIndex = -1;
        let allItems = null;                                 // cache of the "everything" list
        let items = [];
        let typed = input.value;

        list.id = 'suggest-list-' + (++counter);
        list.setAttribute('role', 'listbox');
        input.setAttribute('role', 'combobox');
        input.setAttribute('aria-autocomplete', 'list');
        input.setAttribute('aria-controls', list.id);
        input.setAttribute('aria-expanded', 'false');

        function setOpen(open) {
            list.hidden = !open;
            input.setAttribute('aria-expanded', String(open));
            if (!open) {
                activeIndex = -1;
                input.removeAttribute('aria-activedescendant');
            }
        }

        function updateClear() {
            if (clear) clear.hidden = input.value === '';
        }

        function highlight(index){
            const rows = list.querySelectorAll('li');
            activeIndex = index;
            rows.forEach(function(li, i){
                li.classList.toggle('active', i === index);
            });

            if(index >= 0){
                input.value = items[index].label;
                input.setAttribute('aria-activedescendant', rows[index].id);
                rows[index].scrollIntoView({block: 'nearest'});
            }
            else{
                input.value = typed;
                input.removeAttribute('aria-activedescendant')
            }

            input.setSelectionRange(input.value.length, input.value.length);
            updateClear();
        }

        function render(list_items) {
            items = list_items;
            list.innerHTML = '';
            items.forEach(function (item, i) {
                const li = document.createElement('li');
                li.id = list.id + '-opt-' + i;
                li.setAttribute('role', 'option');
                const a = document.createElement('a');
                a.href = item.url;

                // products get a thumbnail (or a grey square if they have no photo); other rows get none
                let thumb = null;
                if (item.image !== undefined) {
                    thumb = document.createElement(item.image ? 'img' : 'span');
                    thumb.className = 'suggest-thumb';
                    if (item.image) {
                        thumb.src = item.image;
                        thumb.alt = '';
                        thumb.width = 40;
                        thumb.height = 40;
                        thumb.loading = 'lazy';
                    }
                }

                const label = document.createElement('span');
                label.className = 'suggest-label';
                label.textContent = item.label;
                const kind = document.createElement('span');
                kind.className = 'suggest-kind';
                kind.textContent = item.kind;

                if (thumb) a.append(thumb, label, kind); else a.append(label, kind);
                li.appendChild(a);
                list.appendChild(li);
            });
            activeIndex = -1;
            input.removeAttribute('aria-activedescendant');
            setOpen(items.length > 0);
        }

        function load() {
            const q = input.value.trim();
            if (q === '' && !showAll) { setOpen(false); return; }
            if (q === '' && allItems) { render(allItems); return; }

            if (controller) controller.abort();
            controller = new AbortController();
            fetch(url + '?q=' + encodeURIComponent(q), { signal: controller.signal })
                .then(function (r) { return r.json(); })
                .then(function (data) {
                    if (q === '') allItems = data.suggestions;
                    if (document.activeElement !== input) return;   // user already moved on
                    render(data.suggestions);
                })
                .catch(function (err) {
                    if (err.name !== 'AbortError') console.error(err);
                });
        }

        input.addEventListener('input', function () {
            typed = input.value;
            updateClear();
            clearTimeout(timer);
            timer = setTimeout(load, 150);
        });

        input.addEventListener('focus', function () {
            updateClear();
            load();
        });

        input.addEventListener('click', function(){
            if (list.hidden) load();
        });

        if (clear) {
            clear.addEventListener('click', function () {
                input.value = '';
                typed = '';
                updateClear();
                // if this page is showing results for a search, reset them
                if (hadQuery && form) {
                    if (form.requestSubmit) form.requestSubmit(); else form.submit();
                    return;
                }
                input.focus();
                load();
            });
        }

        input.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') { 
                if(activeIndex >= 0) highlight(-1);
                setOpen(false); 
                return; 
            }
            if(e.key === 'ArrowDown' && list.hidden){
                e.preventDefault();
                load();
                return;
            }
            if (list.hidden || !items.length) return;

            if (e.key === 'ArrowDown') {
                e.preventDefault();
                // past the last row, go back to the typed text
                highlight(activeIndex + 1 >= items.length ? -1 : activeIndex + 1);
            } else if (e.key === 'ArrowUp') {
                e.preventDefault();
                // from the typed text, jump to the last row
                highlight(activeIndex === -1 ? items.length - 1 : activeIndex - 1);
            }
        });

        document.addEventListener('click', function (e) {
            if (!wrap.contains(e.target)) setOpen(false);
        });

        //if you press enter, then back button to home page, search box will not be activated.
        if(form){
            form.addEventListener('submit', function(){
                setOpen(false);
                input.blur();
            });
        }

        window.addEventListener('pagehide', function(){
            if (showAll) input.value = input.defaultValue;
        });

        window.addEventListener('pageshow', function(){
            setOpen(false);
            if(showAll) input.value = input.defaultValue;
            typed = input.value;
            if(document.activeElement === input) input.blur();
            updateClear();
        });

        updateClear();
    });
})();