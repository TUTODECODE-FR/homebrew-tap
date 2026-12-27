cask "t2decode" do
  version "1.0.18"
  sha256 "70d094097706eb03ba8626547173cc87ef9d8bfe7d4a4a8146805f7a85766453"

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
