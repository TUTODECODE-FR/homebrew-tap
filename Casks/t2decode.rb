cask "t2decode" do
  version "1.0.8.2"
  sha256 "ee365077d2e0e8322b1c852f83b4ca2b1f58f7d98a52d16129234b86d0358a0d"

  url "https://github.com/TUTODECODE-FR/T2DECODE/releases/download/v#{version}/T2DECODE-macOS.dmg"
  name "T2DECODE"
  desc "Offline simulator and toolkit for networking and cybersecurity"
  homepage "https://tutodecode.org/"

  livecheck do
    url :url
    strategy :github_latest
  end

  app "T2DECODE.app"

  zap trash: [
    "~/Library/Application Support/org.t2decode.app",
    "~/Library/Preferences/org.t2decode.app.plist",
    "~/Library/Saved Application State/org.t2decode.app.savedState",
  ]
end
