cask "t2decode" do
  version "1.0.2.18"
  sha256 "c4fe8d7ee90616c706f011df9394efaf51e688f947dd6bbbb892a4797eb10dcf"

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
