// Click-to-load video: swaps the poster link for the player only when the visitor asks,
// so YouTube/Vimeo get no request (and set no cookies) before that.
document.addEventListener("click", (event) => {
  const link = event.target.closest("[data-video-embed]");
  if (!link) return;
  event.preventDefault();
  const frame = document.createElement("iframe");
  frame.src = link.dataset.videoEmbed;
  frame.title = link.dataset.videoTitle || "";
  frame.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
  frame.allowFullscreen = true;
  frame.className = "video__frame";
  link.replaceWith(frame);
  frame.focus();
});
