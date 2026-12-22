// You're building a command-line tool on top of a free public API. Use https://jsonplaceholder.typicode.com. It has /users, /posts and /todos.
 
// Your task
// Fetch users and their posts. Combine them to answer these questions:
// Which user has written the most posts?
// What is the average post title length per user?
// Which users have posts whose body includes a keyword you choose?
// Fetch the two endpoints in parallel, not one after the other.
// Add a timeout so a slow request gives up after a few seconds.

//Keep the function with simple logic and a timeout for slow requests
const fetchWithTimeout = async (url: string, timeout: number = 10000) => {
    const controller = new AbortController();
    const id = setTimeout(() => controller.abort(), timeout);
    try {
        const response = await fetch(url, { signal: controller.signal });
        clearTimeout(id);
        return response;
    } catch (error) {
        clearTimeout(id);
        throw error;
    }
};

const fetchUsersAndPosts = async () => {
    const [usersResponse, postsResponse] = await Promise.all([
        fetchWithTimeout('https://jsonplaceholder.typicode.com/users'),
        fetchWithTimeout('https://jsonplaceholder.typicode.com/posts')
    ]);

    const users = await usersResponse.json();
    const posts = await postsResponse.json();

    return { users, posts };
};

const analyzePosts = ({ users, posts }: { users: any[]; posts: any[] }) => {
    // Which user has written the most posts?
    const postCounts = users.map(user => {
        const count = posts.filter(post => post.userId === user.id).length;
        return { user, count };
    });
    const mostPosts = postCounts.reduce((max, current) => current.count > max.count ? current : max, { user: null, count: 0 });
    console.log(`User with most posts: ${mostPosts.user?.name} (${mostPosts.count} posts)`);

    // What is the average post title length per user?
    const avgTitleLengths = users.map(user => {
        const userPosts = posts.filter(post => post.userId === user.id);
        const avgLength = userPosts.reduce((sum, post) => sum + post.title.length, 0) / (userPosts.length || 1);
        return { user, avgLength };
    });
    avgTitleLengths.forEach(({ user, avgLength }) => {
        console.log(`Average post title length for ${user.name}: ${avgLength.toFixed(2)}`);
    });

    // Which users have posts whose body includes a keyword you choose?
    const keyword = 'qui'; // example keyword
    const usersWithKeywordPosts = users.filter(user => 
        posts.some(post => post.userId === user.id && post.body.includes(keyword))
    );
    console.log(`Users with posts containing "${keyword}": ${usersWithKeywordPosts.map(u => u.name).join(', ')}`);
};

const main_1 = async () => {
    try {
        const data = await fetchUsersAndPosts();
        analyzePosts(data);
    } catch (error) {
        console.error('Error fetching data:', error);
    }
};

main_1();
    