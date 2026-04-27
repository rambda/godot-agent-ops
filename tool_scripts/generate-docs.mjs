import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const serverPath = path.resolve(__dirname, '../../../../mcp/server.mjs');
const outDir = path.resolve(__dirname, '../docs');

const fileContent = fs.readFileSync(serverPath, 'utf-8');

const match = fileContent.match(/const TOOLS = (\[[\s\S]*?\]);\n\nconst BY_NAME/);

if (!match) {
    console.error("无法在文件中找到 TOOLS 数组！");
    process.exit(1);
}

const toolsString = match[1];
const TOOLS = eval("(" + toolsString + ")");

function formatParams(tool) {
    const schema = tool.inputSchema || {};
    const keys = Object.keys(schema.properties || {});

    if (keys.length === 0) {
        return "_No parameters._\n";
    }

    return "```json\n" + JSON.stringify(schema, null, 2) + "\n```\n";
}

// Group by method prefix
const groups = {};
for (const tool of TOOLS) {
    const prefix = tool.method.split('.')[0].replace('__local__', 'session');
    if (!groups[prefix]) groups[prefix] = [];
    groups[prefix].push(tool);
}

// Generate per-category markdown docs
for (const [cat, tools] of Object.entries(groups)) {
    let md = `# ${cat.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}\n\n`;

    for (const tool of tools) {
        md += `### \`gd ${tool.method}\`\n\n`;
        md += `${tool.description.replace(/\n/g, " ")}\n\n`;
        md += `**Parameters:**\n\n`;
        md += formatParams(tool);
        md += `\n**Example:**\n\n`;
        md += `\`\`\`bash\n`;
        md += `{baseDir}/scripts/gd ${tool.method}\n`;
        md += `\`\`\`\n\n`;
    }

    const outPath = path.join(outDir, `${cat}.md`);
    fs.writeFileSync(outPath, md, 'utf-8');
    console.log(`Generated: ${outPath} (${tools.length} tools)`);
}

console.log('\nDone.');
