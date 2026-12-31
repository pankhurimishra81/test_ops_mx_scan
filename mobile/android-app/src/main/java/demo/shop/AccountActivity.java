package demo.shop;

import android.app.Activity;
import android.os.Bundle;
import android.util.Log;
import android.webkit.WebView;

public class AccountActivity extends Activity {
    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        WebView view = new WebView(this);
        view.getSettings().setJavaScriptEnabled(true);
        view.getSettings().setAllowFileAccess(true);
        view.loadUrl(getIntent().getStringExtra("url"));
        Log.d("Account", "token=" + getIntent().getStringExtra("token"));
        setContentView(view);
    }
}
