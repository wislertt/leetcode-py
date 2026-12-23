import pytest

from leetcode_py import logged_test

from .helpers import assert_remove_vowels, run_remove_vowels
from .solution import Solution


class TestRemoveVowelsFromAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("leetcodeisacommunityforcoders", "ltcdscmmntyfrcdrs"),
            ("aeiou", ""),
            ("a", ""),
            ("u", ""),
            ("z", "z"),
            ("y", "y"),
            ("aaaa", ""),
            ("bbbb", "bbbb"),
            ("rhythm", "rhythm"),
            ("banana", "bnn"),
            ("queue", "q"),
            ("apple", "ppl"),
            ("tattoo", "ttt"),
            ("bcdfghjklmnpqrstvwxyz", "bcdfghjklmnpqrstvwxyz"),
            ("abcdefghijklmnopqrstuvwxyz", "bcdfghjklmnpqrstvwxyz"),
            ("uoieauoiea", ""),
            ("abecidofug", "bcdfg"),
            ("bpwubmjbqxuf", "bpwbmjbqxf"),
            ("fyxhafhcnauhfaifuadoophffyagps", "fyxhfhcnhffdphffygps"),
            (
                "ayypkxfajfiyblxlydqlwccthrqqnzxakjcobgembpzvnlnwhczozcdhxmjh",
                "yypkxfjfyblxlydqlwccthrqqnzxkjcbgmbpzvnlnwhczzcdhxmjh",
            ),
            (
                (
                    "eriggomxuvecgduqbnqwimctelrlpvvsfuciebfkrgtalvmvizihtbhawohimsoqtbxkzy"
                    "xzfkebigknwzpbfbuikwivaabfxmuqhrfqnzrncyvtpylzufeyltvenxcruulhetbxsvmn"
                    "inaedcmdfxrghkcvuwzhmhcoqnqlbiwfctalejzpquizcbcuxpdyetwhkrvjffuvjwsqfk"
                    "fpjghwraishlunreieqevczwervtejuvuicsajxhiheiwdtomyoajijrjgcjinhyhmkxdy"
                    "vuxuhiybmllsmnssycdmcyuyteooafbdroeenywswafwttcvfrvtcubvujuwidojrwnjwg"
                    "qkymfuicmngsogmyxxakquifpstornriakablcqvuscnbvqrbzjsounnkqrdopubyjxtoc"
                    "hyfsuhfjvonhgaitruhurmsskuxtjmvtedkklaqyahwyuotirowhypmthgispzmqzgixdn"
                    "ouevquumnxvfdlbhzecdgelcwdsvmdvsjxcjtpykbmjcoaqiklokifivqhnbbfrueqshjr"
                    "yapbeappwshsunofkrxjtxrohmbogdplmkkwcntccucemsbtophbqohieixvrqqphgyqil"
                    "pwnqyrbopakmggdxoethstosqcxebfuuczefuvjkfqxinnqqyfjpgvuiszvpelfxpeafqh"
                    "ygxznwgomlvmfdtfdsdevjlzjcoswzmklejfssotlszdqrhbdgjawsiwhwchxqipfdscrf"
                    "vdvnoshccmjdjenyrgmjksptwenifhoufkeifpencrigacpirzlyerfjcsjcbdraokomgv"
                    "cnobjrusisacqdxajkylordtwcpsylcgdrssxwnzckjzegerlmdoyukrrbxyckobxwjjkx"
                    "cdrmisawdfurjmfirsimjlkluyevqhunuppnkuzkgenbaffkoclkzxxfsglrnggoisnbrq"
                    "uupbbajdmeswviomueon"
                ),
                (
                    "rggmxvcgdqbnqwmctlrlpvvsfcbfkrgtlvmvzhtbhwhmsqtbxkzyxzfkbgknwzpbfbkwvb"
                    "fxmqhrfqnzrncyvtpylzfyltvnxcrlhtbxsvmnndcmdfxrghkcvwzhmhcqnqlbwfctljzp"
                    "qzcbcxpdytwhkrvjffvjwsqfkfpjghwrshlnrqvczwrvtjvcsjxhhwdtmyjjrjgcjnhyhm"
                    "kxdyvxhybmllsmnssycdmcyytfbdrnywswfwttcvfrvtcbvjwdjrwnjwgqkymfcmngsgmy"
                    "xxkqfpstrnrkblcqvscnbvqrbzjsnnkqrdpbyjxtchyfshfjvnhgtrhrmsskxtjmvtdkkl"
                    "qyhwytrwhypmthgspzmqzgxdnvqmnxvfdlbhzcdglcwdsvmdvsjxcjtpykbmjcqklkfvqh"
                    "nbbfrqshjrypbppwshsnfkrxjtxrhmbgdplmkkwcntcccmsbtphbqhxvrqqphgyqlpwnqy"
                    "rbpkmggdxthstsqcxbfczfvjkfqxnnqqyfjpgvszvplfxpfqhygxznwgmlvmfdtfdsdvjl"
                    "zjcswzmkljfsstlszdqrhbdgjwswhwchxqpfdscrfvdvnshccmjdjnyrgmjksptwnfhfkf"
                    "pncrgcprzlyrfjcsjcbdrkmgvcnbjrsscqdxjkylrdtwcpsylcgdrssxwnzckjzgrlmdyk"
                    "rrbxyckbxwjjkxcdrmswdfrjmfrsmjlklyvqhnppnkzkgnbffkclkzxxfsglrnggsnbrqp"
                    "bbjdmswvmn"
                ),
            ),
            (
                (
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiouaeiou"
                    "aeiouaeiouaeiouaeiou"
                ),
                "",
            ),
        ],
    )
    def test_remove_vowels(self, s: str, expected: str):
        result = run_remove_vowels(Solution, s)
        assert_remove_vowels(result, expected)
