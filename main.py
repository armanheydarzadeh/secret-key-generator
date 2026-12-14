from bottle import route, run, template, request

import secrets



HTML = '''

<div class="container">

    <span class="label">Your Secret Code</span>

    <div class="secret-box" id="secret-code">

        {{code}}

    </div>

    <button onclick="copyCode()">Copy Code</button>

</div>

<script>

    function copyCode() {

        const text = document.getElementById('secret-code').innerText;

        navigator.clipboard.writeText(text).then(() => {

            alert('Code copied!');

        });

    }

</script>
'''





@route('/')

def index():

    length = 32

    if query_length := request.query.length:

        length = int(query_length)

    code = secrets.token_urlsafe(length)

    return template(HTML, code=code)





if __name__ == "__main__":

    run(host='0.0.0.0', port=8080, reloader=True, debug=True)