from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00112', methods=['GET'])
	def Handler00112_get():
		return Handler00112_post()

	@app.route('/api/xpathi-00/Handler00112', methods=['POST'])
	def Handler00112_post():
		RESPONSE = ""

		param = request.form.get("Handler00112")
		if not param:
			param = ""

		map62688 = {}
		map62688['keyA-62688'] = 'a-Value'
		map62688['keyB-62688'] = param
		map62688['keyC'] = 'another-Value'
		bar = map62688['keyB-62688']

		import lxml.etree
		import helpers.utils
		import io

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			strIO = io.StringIO()
			strIO.write('/Employees/Employee[@emplid=\'')
			strIO.write(bar)
			strIO.write('\']')
			query = strIO.getvalue()

			nodes = root.xpath(query)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

