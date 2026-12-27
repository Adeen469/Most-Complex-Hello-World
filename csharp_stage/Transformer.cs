namespace Hello.Stage;

public static class Transformer
{
    public static string Transform(string input)
    {
        byte[] decoded = Convert.FromBase64String(input);
        string text = System.Text.Encoding.UTF8.GetString(decoded);
        char[] chars = text.ToCharArray();
        for (int i = 0; i < chars.Length; i++)
        {
            char c = chars[i];
            if (c >= 'a' && c <= 'z')
            {
                chars[i] = (char)('a' + (c - 'a' + 13) % 26);
            }
            else if (c >= 'A' && c <= 'Z')
            {
                chars[i] = (char)('A' + (c - 'A' + 13) % 26);
            }
        }
        byte[] bytes = System.Text.Encoding.UTF8.GetBytes(new string(chars));
        return Convert.ToBase64String(bytes);
    }
}
