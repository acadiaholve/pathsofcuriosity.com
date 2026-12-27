// Play button on guest pages. Nothing loads from the podcast host (Buzzsprout) until someone presses Play.
// Without JavaScript, the browser's own audio player shows instead.
(function () {
  function clock(s) {
    s = Math.floor(s); var h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, x = s % 60;
    return (h ? h + ':' + (m < 10 ? '0' : '') : '') + m + ':' + (x < 10 ? '0' : '') + x;
  }
  function spoken(s) {
    s = Math.floor(s); var m = Math.floor(s / 60), x = s % 60;
    return m + (m === 1 ? ' minute ' : ' minutes ') + x + (x === 1 ? ' second' : ' seconds');
  }
  document.querySelectorAll('.player').forEach(function (box) {
    var get = function (c) { return box.querySelector('.' + c); };
    var audio = box.querySelector('audio'), play = get('pl-play'), word = get('pl-word'), more = get('pl-more'),
      seek = get('pl-seek'), now = get('pl-now'), total = get('pl-total'), speed = get('pl-speed'), status = get('pl-status');
    var length = +seek.max, dragging = false, counted = false;

    audio.removeAttribute('controls');
    get('pl-ui').hidden = false;

    // describe: also update what a screen reader says for the slider. Skipped while the slider has
    // focus and the episode is simply playing, so it isn't read out every second.
    function show(at, describe) {
      now.textContent = clock(at);
      seek.value = at;
      seek.style.setProperty('--done', Math.min(100, at / length * 100) + '%');
      if (describe || document.activeElement !== seek) seek.setAttribute('aria-valuetext', spoken(at) + ' of ' + spoken(length));
    }
    function go(at) {
      at = Math.max(0, Math.min(length, at));
      audio.currentTime = at; show(at, true);
    }
    function start() {
      var p = audio.play();
      if (p) p.catch(function (err) { if (err.name !== 'AbortError') failed(); });
    }
    function failed() {
      status.textContent = 'The episode didn’t load. Check your connection and press Play again, or use one of the links below.';
      looks(false);
    }
    function looks(playing) {
      box.classList.toggle('playing', playing);
      word.textContent = playing ? 'Pause' : 'Play the episode';
    }

    show(0, true);
    play.addEventListener('click', function () {
      if (!audio.paused) { audio.pause(); return; }
      more.hidden = false;
      status.textContent = '';
      if (audio.error) { var at = +seek.value; audio.load(); audio.currentTime = at; }
      if (!counted && window.trackEvent) { counted = true; window.trackEvent(box.getAttribute('data-count'), 'play-website'); }
      audio.playbackRate = +speed.value;
      start();
    });
    get('pl-back').addEventListener('click', function () { go(audio.currentTime - 15); });
    get('pl-ahead').addEventListener('click', function () { go(audio.currentTime + 30); });
    speed.addEventListener('change', function () { audio.defaultPlaybackRate = audio.playbackRate = +speed.value; });
    seek.addEventListener('input', function () { dragging = true; show(+seek.value, true); });
    seek.addEventListener('change', function () { dragging = false; go(+seek.value); });
    seek.addEventListener('focus', function () { show(+seek.value, true); });

    audio.addEventListener('play', function () { looks(true); });
    audio.addEventListener('pause', function () { looks(false); });
    audio.addEventListener('waiting', function () { status.textContent = 'Loading…'; });
    audio.addEventListener('playing', function () { status.textContent = ''; });
    audio.addEventListener('error', failed);
    audio.addEventListener('timeupdate', function () { if (!dragging && !audio.error) show(audio.currentTime); });
    audio.addEventListener('loadedmetadata', function () {
      if (!isFinite(audio.duration)) return;
      length = Math.floor(audio.duration); seek.max = length; total.textContent = clock(length);
    });
    // Names the episode on a phone's lock screen
    audio.addEventListener('play', function () {
      if ('mediaSession' in navigator && window.MediaMetadata) {
        navigator.mediaSession.metadata = new MediaMetadata({ title: box.getAttribute('data-title'), artist: 'Paths of Curiosity in an AI World' });
      }
    });
  });
})();
