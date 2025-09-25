export default function Navbar() {
  return `
    <nav class="bg-white shadow-md p-4 flex justify-between items-center">
      <a href="/" class="font-bold text-purple-600 text-lg">YouTube Downloader</a>
      <div class="space-x-4">
        <a href="/" class="hover:text-purple-700">Home</a>
        <a href="/about" class="hover:text-purple-700">About</a>
        <a href="/contact" class="hover:text-purple-700">Contact</a>
      </div>
    </nav>
  `;
}
