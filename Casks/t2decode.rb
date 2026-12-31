cask "t2decode" do
  version "1.0.19"
  sha256 "f34478fb0efaba7dde216cf2b9569237fa9086631bb4ea8ea6e8a8f120064f74"

  url "https://github.com/TUTODECODE-FR/T2DECODE/releases/download/v#{version}/T2DECODE-macOS.dmg"
  name "T2DECODE"
  desc "Learn networking, Linux and cybersecurity offline"
  homepage "https://tutodecode.org/t2decode/"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on macos: ">= :catalina"

  app "T2DECODE.app"

  zap trash: [
    "~/Library/Application Support/org.t2decode.app",
    "~/Library/Caches/org.t2decode.app",
    "~/Library/Containers/org.t2decode.app",
    "~/Library/Preferences/org.t2decode.app.plist",
    "~/Library/Saved Application State/org.t2decode.app.savedState",
  ]
end
