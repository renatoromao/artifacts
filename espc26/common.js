// Shared config for the ESPC26 session raffle (Renato Romão, session T30).
// Entries travel through a private ntfy.sh topic (messages are cached for 12 hours).
window.RAFFLE = {
  topic: 'rr-espc26-t30-raffle-q7m2x9k4',
  server: 'https://ntfy.sh',
  publicUrl: 'https://renatoromao.github.io/artifacts/espc26/',
  shortUrl: 'renatoromao.github.io/artifacts/espc26',
  // Primary path: Google Apps Script web app writing to a Google Sheet (no per-network limits)
  gas: 'https://script.google.com/macros/s/AKfycbwQ4SSX5q9Y2JKrpih-oRL9LY9cRbQ7zV4EQtCHYfUe0FW1JLVN3j1W4wqNZ_Jl9iK55w/exec'
};
