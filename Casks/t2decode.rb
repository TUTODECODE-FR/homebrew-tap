cask "t2decode" do
  version "1.0.17"
  sha256 "c0c7f107e6a0e167458799de5b400b651735e5095b50af2b693191093e71c035"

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
