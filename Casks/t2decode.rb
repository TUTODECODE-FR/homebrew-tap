cask "t2decode" do
  version "1.0.2.22"
  sha256 "2e603d54963e4322012ead26a74dbccd010f98fce71794c63a4f468ef2df8daf"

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
