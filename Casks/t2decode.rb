cask "t2decode" do
  version "1.0.2.10"
  sha256 "0a9eadb0ea6f40753382e35f831726fad135e0ac25cdefdbc013eb588bac1ac2"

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
