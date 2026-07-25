cask "t2decode" do
  version "1.0.2.19"
  sha256 "950c6ffa9de5f7400e2330be805c976d2d356db190b4bce6b8072d7cd9186318"

  url "https://downloads.sourceforge.net/project/t2decode/v#{version}/T2DECODE-macOS.dmg",
      verified: "downloads.sourceforge.net/t2decode/"
  name "T2DECODE"
  desc "Offline simulator and toolkit for networking and cybersecurity"
  homepage "https://tutodecode.org/"

  app "T2DECODE.app"

  zap trash: [
    "~/Library/Application Support/org.t2decode.app",
    "~/Library/Preferences/org.t2decode.app.plist",
    "~/Library/Saved Application State/org.t2decode.app.savedState",
  ]
end
